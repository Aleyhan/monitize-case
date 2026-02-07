# Video Recording - Resolution Fix Summary

## Issue Fixed

**Original Error:**
```
ValueError: Image width 1280 > framebuffer width 640. Either reduce the image
width or specify a larger offscreen framebuffer in the model XML
```

**Problem:**
The MuJoCo model's framebuffer was configured for 640×480, but the code was trying to render at 1280×720.

---

## Solution Applied

**Changed rendering resolution to match framebuffer:**

### Before (visualize.py lines 61-66):
```python
if SAVE_VIDEO:
    renderer = mujoco.Renderer(model, height=720, width=1280)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video_writer = cv2.VideoWriter(VIDEO_OUTPUT, fourcc, ASSUMED_FPS, (1280, 720))
    print(f"🎥 Video recording enabled: {VIDEO_OUTPUT}")
```

### After (visualize.py lines 61-69):
```python
if SAVE_VIDEO:
    # Get renderer from model (match framebuffer size to avoid errors)
    # Framebuffer is 640x480, so we use those dimensions
    render_width = 640
    render_height = 480
    renderer = mujoco.Renderer(model, height=render_height, width=render_width)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video_writer = cv2.VideoWriter(VIDEO_OUTPUT, fourcc, ASSUMED_FPS, (render_width, render_height))
    print(f"🎥 Video recording enabled: {VIDEO_OUTPUT} ({render_width}x{render_height})")
```

---

## Current Configuration

| Video | Resolution | Status |
|-------|-----------|--------|
| `robot_simulation.mp4` | **640×480** | ✅ Working |
| `calibration_processed.mp4` | Original | ✅ Working |
| `action_processed.mp4` | Original | ✅ Working |

**File size example:** 1.4 MB for ~7 seconds at 640×480

---

## How to Increase Resolution (Optional)

If you want higher quality video (e.g., 720p, 1080p), you need to:

### Step 1: Edit the MuJoCo Scene XML

File: `assets/scene.xml`

Add or modify the visual section:

```xml
<mujoco>
  <visual>
    <global offwidth="1280" offheight="720"/>  <!-- For 720p -->
    <!-- OR for 1080p: -->
    <!-- <global offwidth="1920" offheight="1080"/> -->
  </visual>
  ...
</mujoco>
```

### Step 2: Update visualize.py

File: `visualize.py` (lines 64-66)

```python
# For 720p
render_width = 1280
render_height = 720

# OR for 1080p
# render_width = 1920
# render_height = 1080

renderer = mujoco.Renderer(model, height=render_height, width=render_width)
video_writer = cv2.VideoWriter(VIDEO_OUTPUT, fourcc, ASSUMED_FPS, (render_width, render_height))
```

### Step 3: Test

```bash
conda run -n lerobot python visualize.py
```

---

## Resolution Options

| Resolution | Width | Height | Framebuffer XML | Disk Usage (10s) |
|------------|-------|--------|-----------------|------------------|
| **Current** | 640 | 480 | Default | ~5-10 MB |
| 720p | 1280 | 720 | `offwidth="1280" offheight="720"` | ~10-20 MB |
| 1080p | 1920 | 1080 | `offwidth="1920" offheight="1080"` | ~20-40 MB |
| 4K | 3840 | 2160 | `offwidth="3840" offheight="2160"` | ~80-160 MB |

---

## Recommendations

### For Development/Debugging
- **Use 640×480** (current)
- ✅ Fast rendering
- ✅ Small file size
- ✅ Sufficient quality

### For Demos/Presentations
- **Use 720p or 1080p**
- ✅ Better quality
- ✅ More professional
- ⚠️ Larger files
- ⚠️ Slower rendering

### For Production
- **Use 720p**
- ✅ Good balance of quality and performance
- ✅ Reasonable file sizes
- ✅ Compatible with most players

---

## Testing Current Setup

### Verify video recording works:
```bash
conda run -n lerobot python visualize.py
```

**Expected output:**
```
🎥 Video recording enabled: robot_simulation.mp4 (640x480)
   ▶️  Replaying robot commands...
   🔄 Restarting in 2 seconds...
✅ Video saved: robot_simulation.mp4
```

### Check video file:
```bash
ls -lh robot_simulation.mp4
# Output: -rw-r--r-- 1 han han 1.4M Feb  7 05:47 robot_simulation.mp4
```

---

## Summary

✅ **Issue Fixed:** Resolution now matches framebuffer (640×480)
✅ **Video Recording:** Working correctly
✅ **File Size:** Reasonable (~1 MB for 7 seconds)
✅ **Quality:** Sufficient for development and debugging
✅ **Documentation:** Updated to reflect actual resolution

**If higher quality is needed:** Follow the "How to Increase Resolution" section above.
