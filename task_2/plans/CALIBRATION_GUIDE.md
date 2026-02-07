# Calibration Recording Guide

**Vision-Based Teleoperation System - VX300s Robot**

This guide explains how to record proper calibration videos for accurate robot control.

---

## Table of Contents

1. [Overview](#overview)
2. [Understanding Calibration](#understanding-calibration)
3. [Pre-Recording Setup](#pre-recording-setup)
4. [Calibration Video Recording Guide](#calibration-video-recording-guide)
5. [Parameter-Specific Instructions](#parameter-specific-instructions)
6. [Verification Checklist](#verification-checklist)
7. [Troubleshooting](#troubleshooting)

---

## Overview

### What is Calibration?

Calibration defines the **full range of motion** for the robot. The calibration video tells the system:
- Where the workspace boundaries are
- What "upright" and "pouring" positions look like
- What fully open and closed gripper look like

### Why is Calibration Important?

```
Calibration Video → Defines Range → Action Video Mapped Within Range → Robot Motion
```

**Without proper calibration:**
- Robot might not reach full workspace
- Pouring motion might be incomplete
- Gripper might not open/close fully

**With proper calibration:**
- Full workspace utilization
- Complete pouring rotation (90° to -90°)
- Full gripper range of motion

---

## Understanding Calibration

### The Two-Video System

1. **`calibration.mp4`** - Defines workspace boundaries (record ONCE)
2. **`action.mp4`** - Actual pouring motion (record each action)

### How Mapping Works

```
CALIBRATION VIDEO (defines range)
   ↓
   Hand at LEFT edge  → Robot Y = -0.20m (left limit)
   Hand at RIGHT edge → Robot Y = +0.20m (right limit)
   Hand UPRIGHT       → Robot wrist = +90° (upright)
   Hand POURING       → Robot wrist = -90° (pouring)
   Hand OPEN          → Gripper = 0.07m (open)
   Hand CLOSED        → Gripper = 0.00m (closed)
   ↓
ACTION VIDEO (motion within range)
   ↓
   Robot follows action relative to calibration range
```

---

## Pre-Recording Setup

### Equipment Needed

- ✅ Webcam or camera (mounted in fixed position)
- ✅ Good lighting (avoid shadows on hand)
- ✅ Plain background (if possible)
- ✅ Your hand (visible in frame)

### Camera Positioning

```
Recommended Setup:
┌─────────────────────────────────┐
│                                 │
│           [Camera]              │  ← Mounted above/behind you
│                 ↓               │
│                                 │
│              YOU                │  ← Sitting/standing comfortably
│           [Hand Motion]         │
│                                 │
│            [Workspace]          │  ← Table or clear area
└─────────────────────────────────┘

Tips:
• Camera should see your full hand
• Keep camera stationary (don't move it!)
• Ensure consistent lighting
• Hand should fill ~30-50% of frame
```

### File Naming

- Calibration video: **`calibration.mp4`**
- Action video: **`action.mp4`**

Place both videos in the project root directory.

---

## First-Person View Camera Setup

### What is First-Person View?

**First-person view** means the camera sees what **you see** when looking at your hand during natural work. This creates the most intuitive mapping between your movements and robot control.

### Why First-Person View?

```
Traditional (Third-Person)     First-Person View (Recommended)
┌─────────────────────┐         ┌─────────────────────┐
│  [Camera on desk]   │         │  [Camera on chest]  │
│         ↓           │         │         ↓           │
│   You → Hand        │         │   Your View → Hand   │
│                     │         │                     │
│  Camera sees YOU    │         │  Camera sees HAND    │
│  looking at hand    │         │  from YOUR perspective│
└─────────────────────┘         └─────────────────────┘
```

**Benefits:**
- ✅ **Natural perspective** - Robot moves the way you see your hand moving
- ✅ **Better intuition** - When you move left, robot moves left (from your perspective)
- ✅ **Full workspace visibility** - Camera follows your natural gaze
- ✅ **Wrist always visible** - Camera angle optimized to see control landmarks

---

### Recommended Camera Setup

#### **Option 1: Chest-Mounted Phone (Best Overall)**

```
SIDE VIEW SETUP:
┌─────────────────────────────────┐
│           [Head]                │
│                ↓                │
│           [Camera]              │  ← Phone mounted on chest
│              └─────┘            │     (action camera mount)
│                ↓                │
│           [Arm]                 │
│              ╱ ↓                │
│         [Forearm]               │
│              ↓                   │
│           [Hand]                │
│              ↓                   │
│        [Workspace/Table]        │
└─────────────────────────────────┘

FRONT VIEW (What Camera Sees):
┌─────────────────────────────────┐
│                                 │
│         TOP of frame            │
│      ┌──────────────────┐       │
│      │                  │       │
│      │    YOUR HAND     │       │  ← Centered, wrist visible
│      │    (wrist)        │       │
│      │                  │       │
│      └──────────────────┘       │
│                                 │
│       BOTTOM of frame            │
│                                 │
└─────────────────────────────────┘
```

**Equipment Needed:**
- ✅ Smartphone with camera app
- ✅ Chest mount strap (action camera mount)
- ✅ Or: DIY mount using elastic band/strapping tape

**Camera Settings:**
- **Angle:** 30-45° downward tilt
- **Distance to hand:** 40-60cm
- **Hand in frame:** 30-50% of frame
- **Resolution:** 720p or higher (1080p recommended)

**Setup Steps:**
1. Download camera app with stabilization (optional but helpful)
2. Mount phone on chest using strap
3. Position phone to point slightly downward
4. Extend arm in front - verify hand is centered
5. Test: Move arm to edges - verify wrist stays in frame
6. Start recording!

---

#### **Option 2: Webcam on Monitor (Alternative)**

```
SETUP:
┌─────────────────────────────────┐
│          [Monitor/Webcam]       │
│                   ↓             │
│              YOU                │  ← Sitting at desk
│           [Hand Motion]         │
│                                 │
│            [Workspace]          │  ← On table/desk
└─────────────────────────────────┘
```

**Equipment Needed:**
- ✅ Webcam (720p or higher)
- ✅ Monitor mount or tripod
- ✅ Stable surface (desk/table)

**Camera Settings:**
- **Angle:** 20-30° downward from horizontal
- **Height:** Chest level when seated
- **Distance:** 50-70cm from workspace
- **Position:** Centered on your workspace

**Setup Steps:**
1. Position webcam on top of monitor or on tripod
2. Angle camera downward toward your workspace
3. Sit in natural working position
4. Verify hand is clearly visible in frame
5. Test arm movements to edges
6. Start recording!

---

### Camera Angle Specifications

| Parameter | Recommended | Acceptable Range |
|-----------|-------------|------------------|
| **Mounting** | Chest or head | Chest → Shoulder height |
| **Tilt Angle** | 30-45° downward | 20-60° |
| **Distance to Hand** | 40-60cm | 30-80cm |
| **Field of View** | Standard (60-70°) | Wide (50-80°) |
| **Hand Coverage** | 30-50% of frame | 20-60% |

### What the Camera Should See

```
IDEAL CAMERA VIEW:
┌─────────────────────────────────────┐
│                                     │
│         TOP of screen                │
│    ←    ARM EXTENT (LEFT)    →      │  ← Wrist still visible
│                                     │
│        ┌───────────────────┐         │
│        │     YOUR WRIST     │         │  ← Always visible!
│        │    (landmark 0)    │         │
│        └───────────────────┘         │
│                                     │
│    ←   ARM EXTENT (RIGHT)    →       │  ← Wrist still visible
│                                     │
│        BOTTOM of screen              │
└─────────────────────────────────────┘

KEY POINT: The wrist (center of hand) should ALWAYS be visible
          at ANY position during calibration.
```

---

### First-Person View Verification Checklist

Before recording calibration, verify:

- [ ] **Camera is stable** - Won't move during recording
- [ ] **Angle is downward** - Camera tilted 30-45° down
- [ ] **Wrist is visible** - When arm extends to ALL edges
- [ ] **Hand fills 30-50% of frame** - Not too small, not too large
- [ ] **Lighting is even** - No shadows on hand
- [ ] **Background is plain** - Simple, uncluttered area

**Test These Movements:**
- [ ] Extend arm FULL LEFT - Wrist still in frame? ✅
- [ ] Extend arm FULL RIGHT - Wrist still in frame? ✅
- [ ] Reach FULL UP - Wrist still in frame? ✅
- [ ] Reach FULL DOWN - Wrist still in frame? ✅
- [ ] Rotate wrist fully - Hand clearly visible? ✅

**If any test fails:**
- Adjust camera angle
- Move camera closer/farther
- Re-test before final recording

---

### DIY Mounting Options

**No chest mount? Try these:**

**Option A: Rubber Band Method**
```
1. Use large rubber band or elastic strap
2. Loop around chest/neck
3. Tape phone securely to strap
4. Position phone pointing downward
5. Adjust angle as needed
```

**Option B: Shirt Mount**
```
1. Use strong tape (athletic tape or gaffer tape)
2. Tape phone directly to shirt/chest
3. Ensure secure (won't fall during recording)
4. Position for downward angle
```

**Option C: Webcam on Tripod**
```
1. Place webcam on tripod at chest height
2. Position in front of you (30-50cm away)
3. Angle downward toward workspace
4. Ensure steady position
```

---

### Common Mistakes to Avoid

❌ **WRONG: Tabletop camera looking up at hand**
```
Camera on table → Hand appears above
Problem: Wrist is obscured by arm
         Unnatural angle
```

❌ **WRONG: Overhead camera looking straight down**
```
Camera mounted high → Looking straight down
Problem: Can't see wrist rotation clearly
          Flat angle
          Not your perspective
```

❌ **WRONG: Handheld camera**
```
Holding phone in other hand
Problem: Too shaky
          Inconsistent distance
          One hand occupied
```

✅ **RIGHT: Chest-mounted, slight downward angle**
```
Camera on chest → Natural perspective
         Sees wrist clearly
         Stable
         Your view
```

---

## Comprehensive Calibration Recording (First-Person View)

### Overview

**Total Duration:** 60-65 seconds

**Goal:** Capture ALL extreme positions for complete workspace calibration

**Recording Structure:**
1. Position (X, Y, Z extremes) - 25 seconds
2. Wrist Rotation (full 180° range) - 15 seconds
3. Pinch/Gripper (full range) - 10 seconds
4. Full Range Combination - 10 seconds
5. Center Return - 5 seconds

---

---

## Comprehensive Calibration Recording Script (60-65 seconds)

### Preparation

1. **Position camera** following First-Person View setup above
2. **Clear workspace area** - Ensure you can extend arm fully
3. **Check hand visibility** - Wrist visible at all positions
4. **Verify tests above** - Arm extends to all edges, wrist stays in frame
5. **Start recording**

### Recording Script

```
═══════════════════════════════════════════════════════════════════════════
PHASE 1: EXTREME POSITION CALIBRATION (X, Y, Z) - 25 seconds
═══════════════════════════════════════════════════════════════════════════

PURPOSE: Capture full workspace boundaries for maximum robot range

[0:00-0:05]  EXTREME LEFT POSITION
             • Extend arm fully to your LEFT (as far as comfortable)
             • Keep wrist visible in frame
             • Hold steady for 3 seconds
             Target: X ≈ 0.0 (left screen edge)

[0:05-0:10]  EXTREME RIGHT POSITION
             • Extend arm fully to your RIGHT (as far as comfortable)
             • Keep wrist visible in frame
             • Hold steady for 3 seconds
             Target: X ≈ 1.0 (right screen edge)

[0:10-0:15]  EXTREME UP POSITION
             • Raise arm as HIGH as comfortable
             • Keep wrist visible in frame
             • Hold steady for 3 seconds
             Target: Y ≈ 0.0 (top screen edge)

[0:15-0:20]  EXTREME DOWN POSITION
             • Lower arm as LOW as comfortable (toward table)
             • Keep wrist visible in frame
             • Hold steady for 3 seconds
             Target: Y ≈ 1.0 (bottom screen edge)

[0:20-0:25]  DEPTH VARIATION (Optional if space allows)
             • Bring hand CLOSER to camera (lean forward slightly)
             • Hold 2 seconds
             • Move hand FARTHER from camera (lean back slightly)
             • Hold 2 seconds
             Target: Shows Z range variation

═══════════════════════════════════════════════════════════════════════════
PHASE 2: WRIST ROTATION (Roll) - Full Pouring Range - 15 seconds
═══════════════════════════════════════════════════════════════════════════

PURPOSE: Capture full 180° rotation range for complete pouring motion

[0:25-0:28]  PALM DOWN (0° reference position)
             • Hold hand flat, palm facing DOWN
             • This establishes 0° reference
             • Hold steady for 3 seconds
             Expected: MediaPipe roll ≈ 0°

[0:28-0:31]  UPRIGHT (Ready to pour - +90°)
             • Rotate wrist so thumb points UP
             • Like holding a glass upright
             • Keep forearm still, only rotate wrist
             • Hold steady for 3 seconds
             Expected: MediaPipe roll ≈ +90°

[0:31-0:34]  HALF POUR (Intermediate - ~45°)
             • Rotate wrist 45° toward pouring position
             • Smooth controlled motion
             • Hold steady for 2-3 seconds
             Expected: MediaPipe roll ≈ +45°

[0:34-0:37]  FULL POUR (Pouring position - -90°)
             • Continue rotating to full pouring tilt
             • Like pouring liquid from a glass
             • Exaggerate the angle slightly for coverage
             • Hold steady for 3 seconds
             Expected: MediaPipe roll ≈ 0° or extreme value

[0:37-0:40]  RETURN TO UPRIGHT
             • Rotate back to upright position
             • Thumb pointing UP again
             • Hold steady for 3 seconds

═══════════════════════════════════════════════════════════════════════════
PHASE 3: PINCH/GRIPPER (Open/Close Range) - 10 seconds
═══════════════════════════════════════════════════════════════════════════

PURPOSE: Capture full gripper range from fully open to fully closed

[0:40-0:43]  FULLY OPEN
             • Spread ALL fingers wide
             • Thumb far from index finger
             • Show palm clearly to camera
             • Hold steady for 3 seconds
             Expected: Pinch ~1.5 (maximum)

[0:43-0:46]  HALF CLOSED
             • Slowly bring thumb toward index finger
             • Show intermediate grip position
             • Hold steady for 2 seconds
             Expected: Pinch ~0.6-0.8 (middle)

[0:46-0:49]  FULLY CLOSED (Pinch)
             • Touch thumb tip to index fingertip
             • Make firm pinch (like holding small object)
             • Hold steady for 3 seconds
             Expected: Pinch ~0.2 (minimum)

[0:49-0:50]  RELEASE
             • Open hand fully again
             • Return to starting position

═══════════════════════════════════════════════════════════════════════════
PHASE 4: FULL RANGE COMBINATION - 10 seconds
═══════════════════════════════════════════════════════════════════════════

PURPOSE: Demonstrate natural movements combining all parameters

[0:50-0:55]  FULL WORKSPACE SWEEP
             • Start: LEFT + UP + UPRIGHT + OPEN
             • Move smoothly to: RIGHT + UP + UPRIGHT + OPEN
             • Continue to: RIGHT + DOWN + POURING + CLOSED
             • End at: LEFT + DOWN + UPRIGHT + OPEN
             • Continuous smooth motion
             • Takes 5 seconds total

[0:55-1:00]  CENTER RETURN
             • Return to center position
             • Palm DOWN, open hand
             • Hold steady for 3 seconds
             • This establishes home reference

═══════════════════════════════════════════════════════════════════════════
STOP RECORDING
═══════════════════════════════════════════════════════════════════════════

Total recording time: 60-65 seconds
```

---

## Quick Reference: Original Calibration (30-45 seconds)

**If you prefer the shorter calibration script**, use this version:

```
═════════════════════════════════════════════════════════════
SECTION 1: POSITION (X, Y) - 15 seconds
═════════════════════════════════════════════════════════════

[0:00-0:03]  Top-LEFT corner - hold
[0:03-0:06]  Move to TOP-RIGHT - hold
[0:06-0:09]  Move to BOTTOM-RIGHT - hold
[0:09-0:12]  Move to BOTTOM-LEFT - hold
[0:12-0:15]  Return to CENTER - hold

═════════════════════════════════════════════════════════════
SECTION 2: WRIST ROTATION - 10 seconds
═════════════════════════════════════════════════════════════

[0:15-0:18]  Palm DOWN (flat) - hold
[0:18-0:21]  Rotate to UPRIGHT (thumb up) - hold
[0:21-0:24]  Rotate to POURING (tilted) - hold
[0:24-0:25]  Return to palm down

═════════════════════════════════════════════════════════════
SECTION 3: PINCH/GRIPPER - 10 seconds
═════════════════════════════════════════════════════════════

[0:25-0:28]  Fully OPEN hand - hold
[0:28-0:30]  Slowly closing to pinch
[0:30-0:33]  Fully CLOSED (pinch) - hold
[0:33-0:35]  Release to open

═════════════════════════════════════════════════════════════
SECTION 4: FINAL - 5 seconds
═════════════════════════════════════════════════════════════

[0:35-0:40]  Return to center, palm down, open hand
[0:40-0:45]  Hold final position (steady)

═════════════════════════════════════════════════════════════
STOP RECORDING
═════════════════════════════════════════════════════════════
```

**Use the shorter script if:**
- Limited recording space
- Quick calibration needed
- Testing the system

**Use the comprehensive 60-65 second script if:**
- Maximum workspace coverage desired
- First-time calibration
- Workspace has changed

---

## General Tips

- ✅ **Move slowly and deliberately** - Fast motion can blur tracking
- ✅ **Hold each position 2-3 seconds** - Ensures clean data capture
- ✅ **Keep hand in frame** - Don't go off-screen
- ✅ **Use smooth motions** - Jerky movements create noise
- ✅ **Exaggerate movements** - Go slightly beyond comfortable range
- ❌ **Don't move the camera** - Keep it stationary
- ❌ **Don't change distance** - Stay at consistent depth
- ❌ **Don't rush** - Take your time for each phase

---

## Parameter-Specific Instructions

### 1. Position (X, Y) - Workspace Boundaries

**What it defines:** Left/right and up/down workspace limits

**Recording Sequence (15 seconds):**

```
┌─────────────────────────────────────────────────────┐
│ Step 1: Top-LEFT Corner                             │
│ • Move hand to TOP-LEFT of workspace               │
│ • Hold for 2-3 seconds                              │
│                                                     │
│ Step 2: Top-RIGHT Corner                            │
│ • Move horizontally to TOP-RIGHT                   │
│ • Keep same height (near top of frame)              │
│ • Hold for 2-3 seconds                              │
│                                                     │
│ Step 3: Bottom-RIGHT Corner                         │
│ • Move vertically down to BOTTOM-RIGHT              │
│ • Keep at right edge                                │
│ • Hold for 2-3 seconds                              │
│                                                     │
│ Step 4: Bottom-LEFT Corner                          │
│ • Move horizontally to BOTTOM-LEFT                 │
│ • Keep at bottom edge                               │
│ • Hold for 2-3 seconds                              │
│                                                     │
│ Step 5: Return to Center                            │
│ • Move back to center of workspace                 │
│ • Hold for 2-3 seconds                              │
└─────────────────────────────────────────────────────┘

Pattern: Rectangle sweep covering full workspace
         Top-Left → Top-Right → Bottom-Right → Bottom-Left → Center
```

**What this achieves:**
- Defines X range: Left edge → Right edge
- Defines Y range: Top edge → Bottom edge
- Robot can now reach any position in this rectangle

**Target Coverage:**
- **Ideal:** X: 0.0 → 1.0, Y: 0.0 → 1.0 (100% screen coverage)
- **Good:** X: 0.2 → 0.8, Y: 0.2 → 0.8 (60% screen coverage)
- **Minimum:** X/Y covers at least 50% of screen

---

### 2. Wrist Rotation (Roll) - Pouring Range

**What it defines:** Upright holding position to pouring position

**Understanding the Coordinate System:**

```
Robot Wrist Angles:
   +90°  = UPRIGHT (palm down, ready to pour)
    0°  = FLAT (palm horizontal, neutral)
   -90°  = POURING (tilted sideways, pouring liquid)

Visualization:
     +90° (UPRIGHT)     0° (FLAT)        -90° (POURING)
          │                 │                   │
          ↓                 ↓                   ↓
       ┌───┐             ┌───┐               ┌───┐
       │ ░░ │             │ ░░ │             │ ░░ │
    ┌──┤ ░░ ├──┐      ┌──┤ ░░ ├──┐      ┌──┤ ░░ ├──┐
    │  │ ░░ │  │      │  │ ░░ │  │      │  │ ░░ │  │
    │  └───┘  │      │  └───┘  │      │  ╱     │  │
    │   hand  │      │   hand  │      │  ╱ hand │  │
    └─────────┘      └─────────┘      └─╱────────┘  │
                                     ╱             │
                                pouring angle     │
```

**Recording Sequence (10 seconds):**

```
┌─────────────────────────────────────────────────────┐
│ Step 1: Palm DOWN (Reference Position)              │
│ • Hold hand flat, palm facing DOWN                  │
│ • This is your 0° reference                         │
│ • Hold for 3 seconds                                │
│                                                     │
│ Step 2: UPRIGHT (Holding Glass)                     │
│ • Rotate wrist 90° so thumb points UP               │
│ • Like holding a glass upright                      │
│ • This is the "ready to pour" position              │
│ • Hold for 3 seconds                                │
│                                                     │
│ Step 3: POURING (Tilted)                            │
│ • Tilt wrist sideways (rotate another 90°)         │
│ • Like pouring from a glass                         │
│ • This is the "pouring" position                    │
│ • Hold for 3 seconds                                │
│                                                     │
│ Step 4: Return to Palm Down                         │
│ • Rotate back to starting position                 │
│ • Hold for 1-2 seconds                              │
└─────────────────────────────────────────────────────┘
```

**Important Notes:**
- **Rotation direction matters:** Note which way you rotate (clockwise vs counter-clockwise)
- **Start from palm down:** This establishes the 0° reference
- **Full range:** Try to cover at least 150° of rotation
- **Smooth rotation:** Don't snap between positions

**Target Values:**
- **Ideal range:** -90° → +90° (180° total)
- **Good range:** Any 150°+ range that includes upright and pouring
- **MediaPipe outputs:** -14.9° → 135.6° (your current calibration)

---

### 3. Pinch/Gripper - Open/Close Range

**What it defines:** Fully open to fully closed gripper

**Understanding Pinch:**

```
Pinch Calculation:
   Pinch Ratio = (Thumb-Index Distance) / (Palm Size)

   This creates a SCALE-INVARIANT measure:
   • Works at any distance from camera
   • Compensates for hand size differences
   • Normalized value (~0.2 to ~1.5)
```

**Recording Sequence (10 seconds):**

```
┌─────────────────────────────────────────────────────┐
│ Step 1: Fully OPEN                                  │
│ • Spread all fingers wide                           │
│ • Thumb far from index finger                       │
│ • Like holding a large object                       │
│ • Hold for 3 seconds                                │
│                                                     │
│ Step 2: Partially Close                             │
│ • Slowly bring thumb toward index                   │
│ • Show intermediate pinch                           │
│ • Hold for 2 seconds                                │
│                                                     │
│ Step 3: Fully CLOSED (Pinch)                        │
│ • Touch thumb tip to index fingertip                │
│ • Firm pinch (like holding small object)            │
│ • Hold for 3 seconds                                │
│                                                     │
│ Step 4: Release                                     │
│ • Open hand fully                                   │
│ • Hold for 2 seconds                                │
└─────────────────────────────────────────────────────┘
```

**Target Values:**
- **Fully open:** Pinch ~1.0 to 1.5
- **Fully closed:** Pinch ~0.2 to 0.4
- **Your current:** 0.203 → 1.340 ✅ (excellent!)

---

### 4. Depth (Z) - Forward/Backward

**What it defines:** Distance from camera (MediaPipe limitation)

**Important Note:**
MediaPipe's Z-coordinate is **relative depth** (very small values ~0.000001). This is a limitation of monocular vision. The system scales these tiny values to meaningful robot depth.

**Recording:**
- No special recording needed
- Just maintain consistent distance from camera
- The system automatically scales Z to robot depth range (0.30m → 0.50m)

---

## Complete Calibration Recording Script

### Step-by-Step Instructions

**Preparation:**
1. Position camera (fixed, good lighting)
2. Clear workspace area
3. Check hand is clearly visible in frame
4. Start recording

**Recording Script (30-45 seconds):**

```
═════════════════════════════════════════════════════════════
SECTION 1: POSITION (X, Y) - 15 seconds
═════════════════════════════════════════════════════════════

[0:00-0:03]  Top-LEFT corner - hold
[0:03-0:06]  Move to TOP-RIGHT - hold
[0:06-0:09]  Move to BOTTOM-RIGHT - hold
[0:09-0:12]  Move to BOTTOM-LEFT - hold
[0:12-0:15]  Return to CENTER - hold

═════════════════════════════════════════════════════════════
SECTION 2: WRIST ROTATION - 10 seconds
═════════════════════════════════════════════════════════════

[0:15-0:18]  Palm DOWN (flat) - hold
[0:18-0:21]  Rotate to UPRIGHT (thumb up) - hold
[0:21-0:24]  Rotate to POURING (tilted) - hold
[0:24-0:25]  Return to palm down

═════════════════════════════════════════════════════════════
SECTION 3: PINCH/GRIPPER - 10 seconds
═════════════════════════════════════════════════════════════

[0:25-0:28]  Fully OPEN hand - hold
[0:28-0:30]  Slowly closing to pinch
[0:30-0:33]  Fully CLOSED (pinch) - hold
[0:33-0:35]  Release to open

═════════════════════════════════════════════════════════════
SECTION 4: FINAL - 5 seconds
═════════════════════════════════════════════════════════════

[0:35-0:40]  Return to center, palm down, open hand
[0:40-0:45]  Hold final position (steady)

═════════════════════════════════════════════════════════════
STOP RECORDING
═════════════════════════════════════════════════════════════
```

---

## Verification Checklist

### Before Recording

- [ ] Camera is in fixed position (won't move)
- [ ] Good lighting (no shadows on hand)
- [ ] Hand is clearly visible in frame
- [ ] Plain or consistent background
- [ ] Know the recording sequence
- [ ] Sufficient space for hand movement

### After Recording

- [ ] Video is 30-45 seconds long
- [ ] All hand positions clearly visible
- [ ] No motion blur (movements were smooth)
- [ ] Hand stayed in frame throughout
- [ ] File named `calibration.mp4`
- [ ] File in project root directory

### After Processing

Run the processing pipeline and verify:

```bash
# Extract features
conda run -n lerobot python extract_super.py

# Check output
head -20 calib_data.csv
```

**Verify these values look reasonable:**

- [ ] X range covers good portion of screen (ideally >50%)
- [ ] Y range covers good portion of screen (ideally >50%)
- [ ] Roll range is at least 150°
- [ ] Pinch range includes both open and closed

---

## Troubleshooting

### Issue: "Robot doesn't move to edges of workspace"

**Cause:** Calibration doesn't cover full screen

**Solution:**
- Re-record calibration with larger sweeps
- Make sure to reach edges of frame
- Hold corner positions longer

---

### Issue: "Wrist rotation is incomplete"

**Cause:** Calibration doesn't show full rotation range

**Solution:**
- Re-record wrist rotation section
- Ensure palm down → upright → pouring positions
- Rotate slowly through full range
- Check rotation direction matches your action video

---

### Issue: "Gripper doesn't open/close fully"

**Cause:** Pinch range doesn't include full open/closed

**Solution:**
- Re-record pinch section
- Show fully spread fingers (open)
- Show tight thumb-index pinch (closed)
- Hold each position 3 seconds

---

### Issue: "Hand tracking fails during recording"

**Cause:** Poor lighting or fast motion

**Solution:**
- Improve lighting (avoid shadows)
- Move more slowly and deliberately
- Keep hand facing camera
- Wear contrasting color sleeve

---

### Issue: "Z (depth) values are all near zero"

**Cause:** This is normal! MediaPipe limitation.

**Solution:**
- No action needed
- System automatically scales Z values
- Depth is controlled by X/Y position in most cases

---

## Current Calibration Values & Target Coverage

### Your System's Current Calibration

```python
# From calib_data_smooth.csv
Position X:  0.3533 → 0.9593  (60.6% of screen width)
Position Y:  0.3974 → 0.8636  (46.6% of screen height)
Position Z:  ~0 (MediaPipe limitation)
Roll:        -14.9° → 135.6°  (150.5° range) ✅
Pinch:       0.203 → 1.340    (Good range) ✅
```

### First-Person View Assessment

| Parameter | Current Coverage | Target for Full Workspace | Status |
|-----------|------------------|---------------------------|--------|
| **Position X** | 0.35 → 0.96 (60.6%) | 0.05 → 0.95 (90%+) | ⚠️ Fair - Needs improvement |
| **Position Y** | 0.40 → 0.86 (46.6%) | 0.05 → 0.95 (90%+) | ⚠️ Fair - Needs improvement |
| **Position Z** | ~0 (tiny range) | Full variation visible | ✅ MediaPipe limitation |
| **Roll** | -14.9° → 135.6° (150.5°) | -90° → +90° (180° ideal) | ✅ Good - Works well |
| **Pinch** | 0.20 → 1.34 | 0.2 → 1.5 (full range) | ✅ Excellent |

**Current Status:** Functional but **limited workspace utilization**

**What This Means:**
- ✅ Wrist rotation and gripper work well
- ⚠️ Robot can only use ~60% of left/right range
- ⚠️ Robot can only use ~47% of up/down range
- 💡 **Improvement:** Record new calibration following First-Person View guide for 90%+ coverage

### Expected Improvement with New Calibration

**If you record new calibration following this guide:**

```
CURRENT (60% coverage):
Your hand moves from 30% → 90% of screen
    ↓
Robot reaches 20% → 80% of workspace
    ↓
Robot misses edges!

NEW (90% coverage recommended):
Your hand moves from 5% → 95% of screen
    ↓
Robot reaches 5% → 95% of workspace
    ↓
Full workspace utilization!
```

**Benefits of 90%+ Coverage:**
- ✅ Robot reaches maximum left/right positions
- ✅ Robot reaches maximum up/down positions
- ✅ Action videos can use entire workspace
- ✅ No edge-cutting or joint limits
- ✅ More natural robot motion

---

## Advanced Tips

### For Best Results

1. **Record multiple takes** - Keep the best one
2. **Check output immediately** - Run `extract_super.py` and verify data
3. **Consistent positioning** - Use same setup for calibration and action
4. **Mark positions** - Use tape on table to mark corner positions
5. **Practice first** - Do a dry run without recording

### Understanding MediaPipe Coordinates

```
MediaPipe Output Range:
   X: 0.0 (left) → 1.0 (right)
   Y: 0.0 (top) → 1.0 (bottom)
   Z: ~0 (relative depth, tiny values)
   Roll: -180° → +180° (rotation angle)
   Pinch: 0.0+ (closed) → 1.5+ (open)

Your calibration should aim for:
   X: 0.1 → 0.9 (or wider)
   Y: 0.1 → 0.9 (or wider)
   Roll: -90° → +90° minimum
   Pinch: 0.2 → 1.5 minimum
```

---

## Quick Reference Card

### Calibration Recording - At a Glance

```
┌────────────────────────────────────────────────────────┐
│  CALIBRATION RECORDING CHECKLIST                       │
├────────────────────────────────────────────────────────┤
│                                                        │
│  PREP (5 min)                                          │
│  ☐ Camera fixed, good lighting                        │
│  ☐ Hand visible in frame                               │
│  ☐ Know the sequence                                   │
│                                                        │
│  RECORD (30-45 sec)                                    │
│  ☐ Position: Sweep rectangle edges                     │
│  ☐ Wrist: Palm down → Upright → Pouring               │
│  ☐ Pinch: Open → Close → Open                         │
│  ☐ Final: Center, palm down, open                     │
│                                                        │
│  VERIFY                                                │
│  ☐ File named: calibration.mp4                         │
│  ☐ In project root directory                          │
│  ☐ Run: python extract_super.py                        │
│  ☐ Check: calib_data.csv looks reasonable             │
│                                                        │
└────────────────────────────────────────────────────────┘
```

---

## Processing After Recording

Once you have recorded `calibration.mp4`:

```bash
# 1. Extract features from video
conda run -n lerobot python extract_super.py

# 2. Clean and smooth the data
conda run -n lerobot python clean_data.py

# 3. Generate robot commands
conda run -n lerobot python run_robot_solver.py

# 4. Visualize in simulation
conda run -n lerobot python visualize.py
```

---

## Summary

### Key Points

1. **Calibration defines workspace limits** - Record full range of motion
2. **Slow, deliberate movements** - Ensures accurate tracking
3. **Hold positions 2-3 seconds** - Clean data capture
4. **Cover all parameters** - Position, Rotation, Pinch
5. **Verify output** - Check extracted data looks reasonable

### Remember

- ✅ Calibration is recorded **ONCE** (unless you change setup)
- ✅ Action videos can be recorded **multiple times** using same calibration
- ✅ Better calibration = better robot performance
- ✅ When in doubt, re-record calibration!

---

## Appendix: Robot Workspace Limits

### Current Robot Target Ranges

```python
# From run_robot_solver.py
X_RANGE = (0.30, 0.50)    # Forward: 30cm to 50cm from base
Y_RANGE = (-0.20, 0.20)   # Left/Right: ±20cm from center
Z_RANGE = (0.10, 0.45)    # Up/Down: 10cm to 45cm from base
POUR_RANGE = (90.0, -90.0) # Wrist: Upright (90°) to Pouring (-90°)
GRIP_RANGE = (0.00, 0.07)  # Gripper: Closed (0mm) to Open (7mm)
```

### How Your Calibration Maps to Robot

```
Video Input                    Robot Output
────────────────────────────────────────────────
X: 0.0 (left)      →  Y: -0.20m (left)
X: 1.0 (right)     →  Y: +0.20m (right)
Y: 0.0 (top)       →  Z: 0.10m (down)
Y: 1.0 (bottom)    →  Z: 0.45m (up)
Roll: calib min    →  90° (upright)
Roll: calib max    →  -90° (pouring)
Pinch: calib min   →  0.00m (closed)
Pinch: calib max   →  0.07m (open)
```

---

## First-Person View Summary

### Key Takeaways

1. **What controls robot movements?**
   - **Wrist X-coordinate** (horizontal) → Robot LEFT/RIGHT
   - **Wrist Y-coordinate** (vertical) → Robot UP/DOWN
   - **Wrist Z-coordinate** (depth) → Robot FORWARD/BACK
   - **Roll angle** → Robot wrist rotation (pouring)
   - **Pinch distance** → Robot gripper open/close

2. **Optimal camera setup:**
   - Chest-mounted or head-mounted camera
   - 30-45° downward tilt
   - 40-60cm distance from hand
   - Stable positioning (no shaking!)

3. **Calibration quality matters:**
   - Current: 60% coverage (functional but limited)
   - Recommended: 90%+ coverage (full workspace)
   - Better calibration = better robot performance

4. **Recording for first-person view:**
   - Camera sees what YOU see
   - Wrist must stay visible at ALL positions
   - Extend to extreme edges (left, right, up, down)
   - Exaggerate wrist rotation for full range

---

**Document Version:** 2.0
**Last Updated:** 2025-02-07
**Project:** Vision-Based Teleoperation - VX300s Robot
**Updates:** Added comprehensive First-Person View section, 60-65 second calibration script, and coverage targets.

For questions or issues, refer to the main project README or system documentation.
