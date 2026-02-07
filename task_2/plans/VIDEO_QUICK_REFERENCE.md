# Video Recording - Quick Reference

## Enable/Disable Video Recording

### visualize.py (Robot Simulation)

**Location:** Lines 11-12
```python
SAVE_VIDEO = True  # Set True to enable, False to disable
VIDEO_OUTPUT = "robot_simulation.mp4"  # Output filename
```

### extract_super.py (Hand Tracking)

**Location:** Lines 9-11
```python
SAVE_VIDEO = True  # Set True to enable, False to disable
OUTPUT_CALIB_VIDEO = "calibration_processed.mp4"
OUTPUT_ACTION_VIDEO = "action_processed.mp4"
```

---

## Output Videos

| File | Description | Resolution | Source |
|------|-------------|------------|--------|
| `robot_simulation.mp4` | 3D robot simulation | 640×480 | MuJoCo renderer |
| `calibration_processed.mp4` | Hand tracking overlay | Original | Input video |
| `action_processed.mp4` | Hand tracking overlay | Original | Input video |

---

## Quick Commands

### Run Everything (with video recording)

```bash
# Extract hand tracking (saves 2 videos)
conda run -n lerobot python extract_super.py

# Clean data (no video)
conda run -n lerobot python clean_data.py

# Generate robot commands (no video)
conda run -n lerobot python run_robot_solver.py

# Visualize robot (saves 1 video)
conda run -n lerobot python visualize.py
```

### Disable Video Recording

Edit both files, set:
```python
SAVE_VIDEO = False
```

---

## Video Features

### robot_simulation.mp4
- ✓ 3D robot model
- ✓ Gripper control
- ✓ Wrist rotation
- ✓ Smooth motion
- ✓ 640×480 @ 30fps

### calibration_processed.mp4 / action_processed.mp4
- ✓ Hand landmark overlay
- ✓ Real-time data display
- ✓ Position (X, Y, Z)
- ✓ Roll angle
- ✓ Pinch (gripper)
- ✓ Frame counter
- ✓ Original video quality

---

## Change Output Filenames

### Robot Simulation
```python
# In visualize.py
VIDEO_OUTPUT = "my_custom_name.mp4"
```

### Hand Tracking Videos
```python
# In extract_super.py
OUTPUT_CALIB_VIDEO = "my_calibration.mp4"
OUTPUT_ACTION_VIDEO = "my_action.mp4"
```

---

## Troubleshooting

**No video created?**
- Check `SAVE_VIDEO = True`
- Check disk space
- Check write permissions

**Video corrupted?**
- Try different codec: `fourcc = cv2.VideoWriter_fourcc(*'XVID')`

**Video too fast/slow?**
- visualize.py: Change `ASSUMED_FPS = 30.0`
- extract_super.py: Uses original video FPS (automatic)

---

## Disk Usage

- 640×480 @ 30fps: ~0.5-1 MB/second
- 10-second video: ~5-10 MB
- 720p @ 30fps: ~1-2 MB/second
- 1080p @ 30fps: ~5-10 MB/second

---

## Performance Impact

- Recording overhead: ~5-10% slower
- Solution: Set `SAVE_VIDEO = False` for speed
