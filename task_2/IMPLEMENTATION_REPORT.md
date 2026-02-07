# Task 2: Vision-Based Teleoperation (Hand to Robot)
## Implementation Report

---

## 1. System Overview

This project implements a **vision-based teleoperation system** that maps human hand motion from video to a **Trossen VX300s 6-DOF robotic arm** in simulation. The system uses Google MediaPipe for 3D hand landmark extraction, a hybrid Inverse Kinematics (IK) strategy for robot control, and MuJoCo for physics simulation.

### Robot Platform
- **Model**: Trossen VX300s (ViperX 300) from MuJoCo Menagerie
- **Degrees of Freedom**: 6 DOF + Gripper
- **Joint Structure**:
  - Waist (joint 1) - Base rotation
  - Shoulder (joint 2) - Upper arm elevation
  - Elbow (joint 3) - Arm bending
  - Forearm Roll (joint 4) - Locked at 0°
  - Wrist Angle (joint 5) - Locked at 0°
  - **Wrist Rotate (joint 6)** - Critical for pouring motion
  - Gripper (joints 7,8) - Symmetric finger control

---

## 2. Pipeline Architecture

The system follows a **five-stage processing pipeline**:

```
┌─────────────────────────────────────────────────────────────────────┐
│                         SYSTEM PIPELINE                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  INPUT VIDEO                │  PROCESSING STAGES                     │
│  ┌──────────────────┐       │                                        │
│  │ calibration.mp4  │───────┼──→ extract_super.py                    │
│  │   (60-65 sec)    │       │      MediaPipe Hand Tracking           │
│  └──────────────────┘       │      → calib_data.csv                  │
│                             │                                        │
│  ┌──────────────────┐       │                                        │
│  │ action.mp4       │───────┼──→ clean_data.py                       │
│  │  (pouring demo)  │       │      Outlier Rejection                 │
│  └──────────────────┘       │      Savitzky-Golay Smoothing          │
│                             │      → calib_data_smooth.csv            │
│                             │          action_data_smooth.csv         │
│                             │                                        │
│                             └──→ run_robot_solver.py                 │
│                                    Hybrid IK + Polynomial Mapping     │
│                                    → robot_commands.csv              │
│                                                                   │
│                             ┌──→ visualize.py                        │
│                             │      MuJoCo Simulation                 │
│                             │      → robot_simulation.mp4            │
│                             │                                        │
└─────────────────────────────┴────────────────────────────────────────┘
```

---

## 3. Stage 1: Vision Feature Extraction (`extract_super.py`)

### Input Data
- **Calibration Video**: `calibration.mp4` (60-65 seconds)
  - Defines full workspace boundaries
  - Captures extreme positions (left/right/up/down)
  - Shows full wrist rotation range (-180° to 0°)
  - Demonstrates gripper open/close states

- **Action Video**: `action.mp4` / `action1.mp4`
  - Actual pouring motion to be replicated
  - Recorded with identical camera setup as calibration

### MediaPipe Hand Tracking Implementation

```python
# Key landmark extraction (extract_super.py:15-33)
- Wrist position (landmark 0): x, y, z coordinates
- Thumb tip (landmark 4) and Index tip (landmark 8)
- Palm vector: Computed from index base (5) to pinky base (17)
```

### Feature Computation

1. **Position (x, y, z)**:
   - Normalized screen coordinates (0.0 to 1.0)
   - Z-scaled by ×1,000,000 for MediaPipe's relative depth

2. **Roll Angle (Critical for Pouring)**:
   ```python
   roll_angle = arctan2(palm_vector_y, palm_vector_x)
   ```
   - Computed from palm orientation vector
   - Range: -180° to +180°

3. **Pinch Distance (Gripper Control)**:
   ```python
   normalized_pinch = ||thumb_tip - index_tip|| / ||wrist - middle_knuckle||
   ```
   - Scale-invariant measure (divides by palm size)
   - Works at any camera distance
   - Range: ~0.2 (closed) to ~1.5 (open)

### Output Files
- `calib_data.csv` - Raw calibration features
- `action_data.csv` - Raw action features
- `calibration_processed.mp4` - Visualization with overlay
- `action_processed.mp4` - Visualization with overlay

---

## 4. Stage 2: Data Cleaning and Smoothing (`clean_data.py`)

### Problem: MediaPipe Tracking Artifacts

Hand tracking from monocular video produces:
- **Teleportation errors**: Sudden jumps when tracking fails
- **High-frequency noise**: Jitter from landmark detection
- **Missing frames**: Brief tracking losses

### Solution: Three-Stage Processing

#### Stage 1: Outlier Rejection ("Teleport Fix")
```python
# clean_data.py:47-62
MAX_DIST_THRESHOLD = 0.1      # 10cm per frame
MAX_ROLL_CHANGE_DEG = 15      # 15° per frame

outlier_mask = ~(dist < 0.1) AND (roll_change < 15°)
```

Frames exceeding these thresholds are marked as outliers and interpolated over.

#### Stage 2: Linear Interpolation
```python
# Replace outliers with NaN, then interpolate
df.loc[outlier_indices, :] = np.nan
df.interpolate(method='linear', limit_direction='both')
```

Maintains trajectory continuity while removing jarring jumps.

#### Stage 3: Per-Parameter Savitzky-Golay Smoothing

Different parameters require different smoothing levels:

| Parameter | Window | Poly Order | Rationale |
|-----------|--------|------------|-----------|
| **Position (x,y,z)** | 25 | 3 | Heavy smoothing for stable trajectories |
| **Roll** | 15 | 2 | Medium smoothing to preserve rotation speed |
| **Pinch** | 11 | 2 | Light smoothing for responsive grasping |

```python
# clean_data.py:93
savgol_filter(df['x'], window=25, polyorder=3)
```

**Why Savitzky-Golay?**
- Preserves peak heights (unlike moving average)
- Computes derivatives accurately
- Minimizes phase shift

### Output Files
- `calib_data_smooth.csv` - Cleaned calibration data
- `action_data_smooth.csv` - Cleaned action data

---

## 5. Stage 3: Inverse Kinematics and Robot Control (`run_robot_solver.py`)

### The Challenge: Mapping Hand to Robot

| Hand Coordinate (MediaPipe) | Robot DOF | Challenge |
|----------------------------|-----------|-----------|
| X (horizontal) | Y (left/right) | Mirroring |
| Y (vertical) | Z (up/down) | Inversion |
| Z (relative depth) | X (forward) | Scale transformation |
| Roll | Wrist Rotate | Non-linear mapping |
| Pinch | Gripper width | Linear mapping |

### Solution: Hybrid IK Strategy

The system uses a **hybrid approach** rather than pure IK:

```
┌──────────────────────────────────────────────────────────────┐
│                  HYBRID IK ARCHITECTURE                      │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  POSITIONING (3-DOF IK)        │  ORIENTATION (Manual)        │
│  ┌─────────────────────┐       │  ┌─────────────────────┐    │
│  │ Waist (joint 1)     │       │  │ Forearm Roll (j4)   │    │
│  │ Shoulder (joint 2)  │◄──IK──┼──┤ Locked at 0°        │    │
│  │ Elbow (joint 3)     │       │  │                     │    │
│  └─────────────────────┘       │  │ Wrist Angle (j5)    │    │
│                                │  │ Locked at 0°        │    │
│  Targets: x, y, z position     │  │                     │    │
│  Library: ikpy                 │  │ Wrist Rotate (j6)   │    │
│                                │  │ Polynomial mapping  │    │
│                                │  │ (PouriING ACTION)   │    │
│                                │  └─────────────────────┘    │
│                                │                             │
│                                │  GRIPPER (Direct)           │
│                                │  ┌─────────────────────┐    │
│                                │  │ Left/Right Fingers  │    │
│                                │  │ Linear pinch map    │    │
│                                │  └─────────────────────┘    │
└──────────────────────────────────────────────────────────────┘
```

### Implementation Details

#### 1. 3-DOF IK for Positioning (run_robot_solver.py:185-195)

```python
# Create 3-DOF chain for IK solving
active_mask = [False] * len(links)
active_mask[1] = True  # Waist
active_mask[2] = True  # Shoulder
active_mask[3] = True  # Elbow

chain = ikpy.chain.Chain(links=links, active_links_mask=active_mask)
```

The IK solver targets a **3D Cartesian position** for the wrist:
```python
ik_sol = chain.inverse_kinematics([tx, ty, tz], initial_position=last_sol)
```

#### 2. Cartesian Mapping with Direction Reversal

**Configuration** (run_robot_solver.py:20-23):
```python
MIRROR_X = True    # Video right → Robot left
REVERSE_Y = True   # Video up → Robot down
REVERSE_Z = False  # Video forward → Robot forward
```

**Mapping Formula** (run_robot_solver.py:307-321):
```python
# Video X → Robot Y (with mirroring)
if MIRROR_X:
    ty = remap(x, c_x_min, c_x_max, Y_RANGE[1], Y_RANGE[0])  # Reversed
else:
    ty = remap(x, c_x_min, c_x_max, Y_RANGE[0], Y_RANGE[1])  # Normal

# Video Y → Robot Z (with up/down reversal)
tz = remap(y, c_y_min, c_y_max, Z_RANGE[0], Z_RANGE[1])
if REVERSE_Y:
    tz = Z_RANGE[0] + (Z_RANGE[1] - tz)  # Flip within range
```

#### 3. Polynomial Regression for Wrist Roll (Critical Innovation)

**Problem**: Linear mapping doesn't capture the non-linear relationship between hand roll and robot wrist angle due to:
- Coordinate system differences
- Camera perspective effects
- Wrist anatomy not being perfectly captured by 2D palm vector

**Solution**: Quadratic polynomial fitting (run_robot_solver.py:220-252)

```python
calibration_mapping = {
    'upright':    {'data_roll': 155.8°, 'robot_roll': 0.0°},
    'palm_down':  {'data_roll': 1.8°,   'robot_roll': -90.0°},
    'pouring':    {'data_roll': -52.8°, 'robot_roll': -180.0°}
}

# Fit quadratic polynomial
roll_coeffs = np.polyfit(data_rolls, robot_rolls, degree=2)
```

**Resulting Equation**:
```
robot_roll = -0.005101 × data_roll² + 1.388512 × data_roll - 92.510494
```

**Verification**:
```
upright   (155.8°) →  0.0° robot ✓
palm_down (  1.8°) → -90.0° robot ✓
pouring   (-52.8°) → -180.0° robot ✓
```

This provides **accurate pouring motion** that linear interpolation cannot achieve.

#### 4. Final Joint Configuration (run_robot_solver.py:329-348)

```python
# After IK solves position:
ik_sol[4] = 0.0  # Forearm Roll: LOCKED
ik_sol[5] = 0.0  # Wrist Angle: LOCKED

# Wrist Rotate: Polynomial-mapped pouring action
ik_sol[6] = radians(apply_polynomial_mapping(roll, roll_coeffs))

# Gripper: Linear pinch mapping
ik_sol[7] = remap(pinch, c_pinch_min, c_pinch_max, GRIP_RANGE[0], GRIP_RANGE[1])
ik_sol[8] = ik_sol[7]  # Symmetric
```

### Robot Target Limits

| Axis | Range | Physical Meaning |
|------|-------|------------------|
| X (forward) | 0.20 - 0.60m | 40cm depth range |
| Y (left/right) | -0.20 - 0.20m | 40cm lateral range |
| Z (up/down) | 0.02 - 0.55m | 53cm vertical range |
| Wrist Roll | -180° - 0° | Full pouring range |
| Gripper | 0.00 - 0.07m | 7mm finger width |

### Output File
- `robot_commands.csv` - 9 columns (joint_0 through joint_8), one row per video frame

---

## 6. Stage 4: Simulation and Visualization (`visualize.py`)

### MuJoCo Physics Simulation

**Scene Configuration**:
- Robot model: `assets/vx300s_clean.urdf` (preprocessed from Trossen URDF)
- Scene: `assets/scene.xml` (includes lighting, ground plane, skybox)
- Camera: Azimuth -15°, Elevation -45°, Distance 2.0m

### Joint Mapping (visualize.py:32-60)

| CSV Column | Robot Joint | Purpose |
|------------|-------------|---------|
| joint_0 | (skipped) | Fixed base |
| joint_1 | waist | Base rotation |
| joint_2 | shoulder | Upper arm elevation |
| joint_3 | elbow | Arm bending |
| joint_4 | forearm_roll | Locked at 0° |
| joint_5 | wrist_angle | Locked at 0° |
| joint_6 | **wrist_rotate** | **PouriNG ACTION** |
| joint_7 | left_finger | Gripper (positive) |
| joint_8 | right_finger | Gripper (negative, symmetric) |

### Symmetric Gripper Control (visualize.py:101-104)

```python
grip_width = joint_values[7]
data.qpos[left_finger_id] = grip_width    # Opens outward
data.qpos[right_finger_id] = -grip_width  # Mirrored motion
```

### Timing Synchronization

**Critical for 1:1 video-to-robot mapping**:

```python
ASSUMED_FPS = 60.0  # Must match source video FPS
```

The system uses **adaptive timing** to maintain exact frame rate:
```python
target_time = frame_start + (i + 1) / ASSUMED_FPS
remaining_time = target_time - current_time
if remaining_time > 0:
    time.sleep(remaining_time)
```

### Output
- `robot_simulation.mp4` - 640×480, 60 FPS video of robot executing the motion

---

## 7. Calibration System

### Two-Video Approach

The system uses a **separation of concerns** for calibration:

```
CALIBRATION VIDEO (Recorded ONCE)
├─ Defines workspace boundaries
├─ Establishes roll → wrist mapping
├─ Sets gripper open/close range
└─ Used for ALL subsequent action videos

ACTION VIDEO (Recorded multiple times)
├─ Contains actual motion to replicate
├─ Mapped RELATIVE to calibration range
└─ Can be any motion within calibration bounds
```

### Calibration Recording Protocol (from CALIBRATION_GUIDE.md)

**Duration**: 60-65 seconds

**Structure**:
1. **Phase 1 (25s)**: Extreme positions (left/right/up/down/depth)
2. **Phase 2 (15s)**: Wrist rotation (palm down → upright → pouring)
3. **Phase 3 (10s)**: Pinch range (open → close → open)
4. **Phase 4 (10s)**: Full combination movements
5. **Phase 5 (5s)**: Return to center

### First-Person View Camera Setup

**Optimal Configuration**:
- Mounting: Chest or head-mounted
- Tilt angle: 30-45° downward
- Distance to hand: 40-60cm
- Hand coverage: 30-50% of frame

**Why First-Person View?**
- Natural perspective mapping
- Intuitive control (hand left → robot left)
- Full workspace visibility
- Wrist landmarks always visible

### Current Calibration Coverage

| Parameter | Current Range | Screen Coverage | Target |
|-----------|---------------|-----------------|--------|
| Position X | 0.35 → 0.96 | 60.6% | 90%+ |
| Position Y | 0.40 → 0.86 | 46.6% | 90%+ |
| Roll | -14.9° → 135.6° | 150.5° | 180° |
| Pinch | 0.20 → 1.34 | Full | ✅ Excellent |

**Status**: Functional with **limited workspace utilization** (60% horizontal, 47% vertical). A re-record following the First-Person View guide would achieve 90%+ coverage.

---

## 8. Achieved Outputs and Datasets

### Input Videos
- `calibration.mp4` - 60-65 second workspace definition
- `action.mp4` - Pouring demonstration
- `action1.mp4` - Alternative action

### Intermediate Data Products
- `calib_data.csv` - Raw MediaPipe landmarks (N frames × 5 features)
- `action_data.csv` - Raw action landmarks
- `calib_data_smooth.csv` - Cleaned, smoothed calibration data
- `action_data_smooth.csv` - Cleaned, smoothed action data

### Robot Commands
- `robot_commands.csv` - Joint angles for all DOFs (N frames × 9 joints)
  - Format: One row per video frame
  - Columns: joint_0 through joint_8
  - Values in radians for rotational joints, meters for gripper

### Visualization Videos
- `calibration_processed.mp4` - Hand tracking overlay with live metrics
- `action_processed.mp4` - Action video with tracking visualization
- `robot_simulation.mp4` - MuJoCo simulation of robot executing motion

### Documentation
- `README.md` - Project overview
- `CALIBRATION_GUIDE.md` - Comprehensive recording guide
- `WRIST_ROLL_MAPPING_SUMMARY.md` - Polynomial mapping implementation
- `DIRECTION_REVERSAL_GUIDE.md` - Coordinate system configuration

---

## 9. Technical Innovations

### 1. Hybrid IK Strategy
Combines analytical IK for positioning with direct control for orientation, enabling accurate pouring motion that full 6-DOF IK struggles with.

### 2. Polynomial Roll Mapping
Quadratic regression captures non-linearities in hand-to-robot wrist mapping, providing accurate pouring trajectories.

### 3. Per-Parameter Smoothing
Different smoothing parameters for position vs. rotation vs. gripper optimize each control axis independently.

### 4. First-Person View Calibration
Chest-mounted camera setup creates intuitive, natural mapping between human motion and robot control.

### 5. Scale-Invariant Pinch Metric
Normalizing pinch distance by palm size makes gripper control work at any camera distance.

---

## 10. Limitations and Future Improvements

### Current Limitations

1. **Workspace Coverage** (~60%):
   - Current calibration covers only central screen area
   - Robot cannot reach full workspace boundaries

2. **MediaPipe Z-Coordinate**:
   - Monocular depth is relative (tiny values ~0.000001)
   - Scaled by ×1,000,000 for readability
   - True depth estimation would require stereo cameras

3. **Single-Arm Control**:
   - No bilateral symmetry or dual-arm coordination

4. **No Force Feedback**:
   - Open-loop control only
   - No collision avoidance or contact handling

### Potential Improvements

1. **Improved Calibration**:
   - Re-record with 90%+ screen coverage
   - Use First-Person View guide strictly

2. **Advanced IK Methods**:
   - Null-space control for redundancy resolution
   - Jacobian-based IK with collision avoidance

3. **Multi-Modal Fusion**:
   - Combine MediaPipe with IMU data
   - Use depth camera (RealSense) for better Z

4. **Real-Time Control**:
   - Pipeline currently processes offline videos
   - Could stream live for real-time teleoperation

---

## 11. Conclusion

This implementation successfully demonstrates **vision-based teleoperation** from human hand motion to a 6-DOF robot arm. The system:

- ✅ Extracts 3D hand landmarks from monocular video using MediaPipe
- ✅ Maps hand position and wrist rotation to robot end-effector pose
- ✅ Implements hybrid IK with polynomial wrist mapping for accurate pouring
- ✅ Visualizes results in MuJoCo physics simulation
- ✅ Achieves frame-accurate timing synchronization (60 FPS)

The **key innovation** is the hybrid IK strategy combined with **quadratic polynomial regression** for wrist roll mapping, which successfully captures the pouring motion - the primary task objective. The system provides a complete pipeline from raw video to robot control, with modular components that can be improved independently.

---

## Appendix: File Structure

```
task_2/
├── assets/
│   ├── vx300s.urdf              # Original Trossen URDF
│   ├── vx300s_clean.urdf        # Processed for MuJoCo
│   ├── scene.xml                # MuJoCo scene definition
│   └── meshes/                  # 3D model files
│
├── plans/
│   ├── README.md                # Project overview
│   ├── CALIBRATION_GUIDE.md     # Recording instructions
│   ├── WRIST_ROLL_MAPPING_SUMMARY.md
│   └── DIRECTION_REVERSAL_GUIDE.md
│
├── Python Scripts
│   ├── extract_super.py         # MediaPipe feature extraction
│   ├── clean_data.py            # Data smoothing
│   ├── run_robot_solver.py      # IK + control generation
│   ├── visualize.py             # MuJoCo simulation
│   ├── clean_urdf.py            # URDF preprocessing
│   └── wrist_pour_test.py       # Wrist testing utility
│
├── Input Videos
│   ├── calibration.mp4          # Workspace definition
│   ├── action.mp4               # Pouring demo
│   └── action1.mp4              # Alternative action
│
└── This Report
    └── IMPLEMENTATION_REPORT.md
```

---

**Project**: Vision-Based Teleoperation - VX300s Robot
**Date**: 2025-02-07
**Frameworks**: MediaPipe, ikpy, MuJoCo, OpenCV, SciPy
**Language**: Python 3.x
