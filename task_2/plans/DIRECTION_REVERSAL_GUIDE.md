# Direction Reversal Configuration

## Quick Reference

Location: `run_robot_solver.py` lines 20-23

```python
# DIRECTION REVERSAL: Set to True to reverse movement directions
MIRROR_X = True   # Reverse Left/Right (video right → robot left)
REVERSE_Y = True  # Reverse Up/Down (video up → robot down)
REVERSE_Z = False # Reverse Forward/Backward (video forward → robot back)
```

---

## Current Settings

| Dimension | Video → Robot | Status | Effect |
|-----------|---------------|--------|--------|
| **Left/Right (X)** | Video X → Robot Y | **REVERSED** | Video right → Robot left |
| **Up/Down (Y)** | Video Y → Robot Z | **REVERSED** | Video up → Robot down |
| **Forward/Back (Z)** | Video Z → Robot X | **NORMAL** | Video forward → Robot forward |

---

## How to Change Directions

### Reverse Left/Right

```python
MIRROR_X = True   # Video right → Robot left (inverted)
MIRROR_X = False  # Video right → Robot right (normal)
```

### Reverse Up/Down

```python
REVERSE_Y = True  # Video up → Robot down (inverted)
REVERSE_Y = False # Video up → Robot up (normal)
```

### Reverse Forward/Backward

```python
REVERSE_Z = True  # Video forward → Robot back (inverted)
REVERSE_Z = False # Video forward → Robot forward (normal)
```

---

## How It Works

The reversal uses the formula:

```python
# For example, reversing Z (up/down):
tz = remap(row['y'], c_y_min, c_y_max, Z_RANGE[0], Z_RANGE[1])
if REVERSE_Y:
    tz = Z_RANGE[0] + (Z_RANGE[1] - tz)  # Flip the direction
```

This effectively flips the mapped value within the range.

**Example with Z_RANGE = (0.02, 0.55):**
- Normal: 0.10 → 0.10 (no change)
- Reversed: 0.10 → 0.47 (flipped within range)

---

## Testing After Changes

```bash
# 1. Regenerate robot commands
conda run -n lerobot python run_robot_solver.py

# 2. Check output for direction status
# Look for this section:
# 🎯 COORDINATE MAPPING (FPV → Cartesian - TRUE 3D):
#    ├─ Video X (horizontal) → Robot Y (left/right):  (-0.2, 0.2)
#    │  └─ Direction: REVERSED
#    ├─ Video Y (vertical)   → Robot Z (up/down):     (0.02, 0.55)
#    │  └─ Direction: REVERSED (up→down)
#    └─ Video Z (depth)      → Robot X (forward):     (0.2, 0.6)
#       └─ Direction: NORMAL (forward→forward)

# 3. Visualize to verify movements
conda run -n lerobot python visualize.py
```

---

## Common Scenarios

### "Robot moves left when I move right"
**Solution:** `MIRROR_X = True`

### "Robot moves down when I move up"
**Solution:** `REVERSE_Y = True`

### "Robot moves back when I move forward"
**Solution:** `REVERSE_Z = True`

### "Everything is mirrored!"
**Solution:** Set all to `True`
```python
MIRROR_X = True
REVERSE_Y = True
REVERSE_Z = True
```

---

## Coordinate System Reference

**Robot Base Frame:**
- +X = Forward (away from base)
- +Y = Left (robot's left side)
- +Z = Up (vertical)

**Video Coordinates (MediaPipe):**
- X = Horizontal (left to right in image)
- Y = Vertical (top to bottom in image)
- Z = Depth (relative to camera/hand)

**Mapping:**
- Video X → Robot Y (left/right)
- Video Y → Robot Z (up/down)
- Video Z → Robot X (forward/back)
