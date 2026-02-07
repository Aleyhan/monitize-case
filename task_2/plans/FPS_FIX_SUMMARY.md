# FPS Fix Summary - Why Video Lengths Were Different

## Question

> "Why the real video length and visualize length is not same, due to frames number?"

**Answer:** Yes! It was due to **FPS mismatch**, not frame numbers.

---

## What Was Wrong

### Before Fix

| Video | FPS | Frames | Duration |
|-------|-----|--------|----------|
| Original action.mp4 | **59.93** | 1318 | **21.99s** |
| Robot visualization | **30** (wrong!) | 1313 | **43.77s** ❌ |

**Problem:** Robot moved in **2x slow motion**!

### After Fix

| Video | FPS | Frames | Duration |
|-------|-----|--------|----------|
| Original action.mp4 | **59.93** | 1318 | **21.99s** |
| Robot visualization | **60** (correct!) | 1313 | **21.88s** ✅ |

**Result:** ✅ **Timing matched!** Robot moves at same speed as your hand.

---

## The Fix

### Changed Files

#### 1. `run_robot_solver.py` (Line 28)

```python
# Before:
FPS = 30.0  # frames per second

# After:
FPS = 60.0  # frames per second (MATCH YOUR VIDEO FPS!)
```

#### 2. `visualize.py` (Line 109)

```python
# Before:
ASSUMED_FPS = 30.0 # Match the value from your solver

# After:
ASSUMED_FPS = 60.0 # Match the value from your solver (AND YOUR VIDEO FPS!)
```

---

## Why This Happened

### Frame Count vs Duration

**Frame count:**
- Original video: 1318 frames
- Extracted: 1313 frames (5 lost = 0.4% loss, normal)
- Robot commands: 1313 frames

**Duration depends on FPS:**
```
Duration = Frames / FPS

At 30 fps:  1313 / 30  = 43.77 seconds (2x too slow!)
At 60 fps:  1313 / 60  = 21.88 seconds (correct!)
```

**Same frames, different speed due to FPS setting!**

---

## How to Check Your Video's FPS

### Quick Check

```bash
conda run -n lerobot python3 -c "
import cv2
cap = cv2.VideoCapture('action.mp4')
fps = cap.get(cv2.CAP_PROP_FPS)
print(f'Video FPS: {fps:.2f}')
cap.release()
"
```

### Expected Output

For your videos:
```
Video FPS: 59.93
```

So you should use `FPS = 60.0` in both files.

---

## Common FPS Values

| Video Source | Typical FPS | Setting |
|--------------|-------------|---------|
| Smartphone (iPhone/Android) | 60 | `FPS = 60.0` |
| Standard webcam | 30 | `FPS = 30.0` |
| Film/Cinema | 24 | `FPS = 24.0` |
| Slow motion | 120-240 | `FPS = 120.0` (or 240) |

---

## Testing the Fix

### 1. Check Video FPS

```bash
conda run -n lerobot python3 -c "
import cv2
cap = cv2.VideoCapture('action.mp4')
fps = cap.get(cv2.CAP_PROP_FPS)
print(f'Video FPS: {fps:.2f}')
cap.release()
"
```

### 2. Update FPS in Both Files

Edit to match your video:
- `run_robot_solver.py` line 28
- `visualize.py` line 109

### 3. Regenerate Robot Commands

```bash
conda run -n lerobot python run_robot_solver.py
```

Look for:
```
📊 FRAME SUMMARY:
   ├─ Original Video Frames:  1313 (21.9s)  ← Should match video!
```

### 4. Visualize and Verify

```bash
conda run -n lerobot python visualize.py
```

**Check:** Robot timing should match video timing!

---

## Verification

### Your System Now

```
Original Video:  21.99 seconds @ 59.93 fps
Robot Commands:  21.88 seconds @ 60 fps
Difference:       0.11 seconds (0.5% - negligible!)
```

✅ **Perfect timing match!**

---

## Documentation

Full guide: `FPS_MATCHING_GUIDE.md`

Includes:
- How to check video FPS
- How to update settings
- Troubleshooting timing issues
- Multiple video scenarios

---

## Summary

**Question answered:** Yes, it was due to FPS, not frame numbers!

**What happened:**
- Your video: 60 fps
- System setting: 30 fps
- Result: 2x slow motion

**What we did:**
- Changed FPS from 30 to 60 in both files
- Regenerated robot commands
- Now timing matches perfectly

**Result:**
- ✅ Original video: ~22 seconds
- ✅ Robot visualization: ~22 seconds
- ✅ Robot moves at same speed as your hand!

**Key takeaway:** Always match the system FPS to your video's actual FPS!
