# FPS Matching Guide - Why Video and Visualization Lengths Differ

## The Problem

**Symptom:** Robot visualization plays at different speed than original video.

**Example:**
- Original video: 22 seconds
- Robot visualization: 44 seconds (2x slower!)

**Cause:** **FPS mismatch** between original video and system settings.

---

## Root Cause Analysis

### Your Video vs System Settings

| File | FPS | Frames | Duration |
|------|-----|--------|----------|
| **Original action.mp4** | **59.93 (~60)** | 1318 | 21.99s |
| **action_data.csv** | N/A (extracted) | 1313 | N/A |
| **robot_commands.csv** | **30 (WRONG!)** | 1313 | 43.77s ❌ |
| **robot_commands.csv** | **60 (CORRECT!)** | 1313 | 21.9s ✅ |

**What happened:**
1. Your video is recorded at **~60 fps**
2. The system was set to **30 fps**
3. Same frame count, but slower playback = **2x slow motion**

---

## The Fix

### Files to Update

Two files control FPS:

#### 1. `run_robot_solver.py` (Line 28)

**Before:**
```python
FPS = 30.0  # frames per second
```

**After:**
```python
FPS = 60.0  # frames per second (MATCH YOUR VIDEO FPS!)
```

#### 2. `visualize.py` (Line 109)

**Before:**
```python
ASSUMED_FPS = 30.0 # Match the value from your solver
```

**After:**
```python
ASSUMED_FPS = 60.0 # Match the value from your solver (AND YOUR VIDEO FPS!)
```

### Regenerate Commands

After changing FPS, regenerate robot commands:

```bash
conda run -n lerobot python run_robot_solver.py
```

**Output should show correct timing:**
```
📊 FRAME SUMMARY:
   ├─ Original Video Frames:  1313 (21.9s)  ← Matches original!
   ├─ Robot Command Frames:   1313 (21.9s)
   ├─ Frame Ratio:            1.0000x
   └─ Status:              ✅ PASS
```

---

## How to Check Your Video's FPS

### Method 1: Using OpenCV (Python)

```python
import cv2
cap = cv2.VideoCapture('action.mp4')
fps = cap.get(cv2.CAP_PROP_FPS)
frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
duration = frame_count / fps
print(f"FPS: {fps:.2f}")
print(f"Frames: {frame_count}")
print(f"Duration: {duration:.2f} seconds")
cap.release()
```

### Method 2: Using ffprobe (Command Line)

```bash
ffprobe -v error -select_streams v:0 -of default=noprint_wrappers=1:nokey=1 \
  -show_entries stream=r_frame_rate,duration,nb_read_frames action.mp4
```

### Method 3: Using MediaInfo (GUI)

- Install MediaInfo
- Open your video file
- Look for "Frame rate" value

---

## Common Video FPS Values

| Video Type | Typical FPS | Setting to Use |
|------------|-------------|----------------|
| Smartphone video | 60 | `FPS = 60.0` |
| Standard video | 30 | `FPS = 30.0` |
| Film/Cinema | 24 | `FPS = 24.0` |
| Slow motion | 120 or 240 | `FPS = 120.0` or `FPS = 240.0` |
| Webcam | 25-30 | `FPS = 30.0` (use actual from video) |

---

## Frame Loss Explanation

You may notice slight frame count differences:

```
Original video:  1318 frames
Extracted data:  1313 frames
Lost:            5 frames (0.4%)
```

**Why frames are lost:**
- Hand not detected in some frames
- Hand tracking failed temporarily
- Video compression artifacts

**This is normal!** A few lost frames won't noticeably affect the robot motion.

---

## Impact of Wrong FPS

### Too Low (e.g., video is 60fps, system is 30fps)

**Symptoms:**
- ❌ Robot moves in slow motion
- ❌ Video takes 2x longer to play
- ❌ Robot movements don't match your hand timing

**Fix:** Increase FPS to match video

### Too High (e.g., video is 30fps, system is 60fps)

**Symptoms:**
- ❌ Robot moves too fast (2x speed)
- ❌ Video plays in half the time
- ❌ Robot movements are jerky and rushed

**Fix:** Decrease FPS to match video

---

## Complete Workflow with FPS Check

### Step 1: Check Video FPS

```bash
conda run -n lerobot python3 -c "
import cv2
cap = cv2.VideoCapture('action.mp4')
fps = cap.get(cv2.CAP_PROP_FPS)
print(f'Video FPS: {fps:.2f}')
cap.release()
"
```

### Step 2: Update FPS in Both Files

**run_robot_solver.py (line 28):**
```python
FPS = 60.0  # Use your video's actual FPS
```

**visualize.py (line 109):**
```python
ASSUMED_FPS = 60.0  # Use same value as above
```

### Step 3: Regenerate Commands

```bash
conda run -n lerobot python run_robot_solver.py
```

### Step 4: Verify Timing

Check the output shows correct duration:
```
Original Video Frames:  1313 (21.9s)  ← Should match your video duration!
```

### Step 5: Visualize

```bash
conda run -n lerobot python visualize.py
```

**Result:** Robot moves at same speed as your hand in the video!

---

## Multiple Videos with Different FPS?

If your calibration and action videos have different FPS:

### Option 1: Use Action Video FPS (Recommended)

Set both files to match the **action** video FPS (since that's what matters for robot control).

```python
FPS = 60.0  # Action video FPS
ASSUMED_FPS = 60.0  # Same
```

### Option 2: Re-record Videos

Record both calibration and action at the same FPS (easiest approach).

---

## Quick Reference

### For 60 fps Videos (Smartphone)
```python
FPS = 60.0
ASSUMED_FPS = 60.0
```

### For 30 fps Videos (Standard)
```python
FPS = 30.0
ASSUMED_FPS = 30.0
```

### For 24 fps Videos (Film)
```python
FPS = 24.0
ASSUMED_FPS = 24.0
```

---

## Summary

✅ **Issue:** FPS mismatch causes wrong playback speed
✅ **Fix:** Set `FPS` and `ASSUMED_FPS` to match your video
✅ **Result:** Robot timing matches video timing

**Key Points:**
- Check your video FPS first
- Update BOTH `run_robot_solver.py` and `visualize.py`
- Regenerate robot commands after changing FPS
- Verify timing in the output matches your video duration

**Your videos:** ~60 fps → Set both to `60.0` ✅
