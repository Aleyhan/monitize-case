# Quick Tuning Guide - Wrist Roll Mapping

## Quick Configuration

Location: `run_robot_solver.py` lines 218-221

```python
# Fit polynomial (degree 2 = quadratic) for wrist roll mapping
POLY_DEGREE = 2                  # 1=linear, 2=quadratic, 3=cubic
roll_coeffs = fit_polynomial_mapping(data_rolls, robot_rolls, POLY_DEGREE)

# Reverse direction option (set to True if wrist moves opposite to hand)
REVERSE_WRIST_ROLL = False
```

---

## Common Adjustments

### Problem: Wrist moves OPPOSITE to hand
**Solution:**
```python
REVERSE_WRIST_ROLL = True
```

### Problem: Movements don't match well (too linear)
**Solution:**
```python
POLY_DEGREE = 3  # Try cubic fit
```

### Problem: Movements too erratic/jerky
**Solution:**
```python
POLY_DEGREE = 1  # Revert to linear fit
```

### Problem: Pouring angle wrong (e.g., -150° instead of -180°)
**Solution:**
```python
# Line 206 - Change target robot angle
calibration_mapping['pouring']['robot_roll'] = -150.0
```

### Problem: Upright position wrong
**Solution:**
```python
# Line 196 - Change target robot angle
calibration_mapping['upright']['robot_roll'] = 10.0  # or whatever angle
```

---

## Test After Each Change

```bash
# 1. Regenerate robot commands
conda run -n lerobot python run_robot_solver.py

# 2. Visualize results
conda run -n lerobot python visualize.py
```

**What to watch for:**
- ✓ Wrist starts at correct position
- ✓ Direction matches hand movement
- ✓ Pouring angle looks natural
- ✓ Motion is smooth, not jerky

---

## Current Settings (Working)

```python
POLY_DEGREE = 2           # Quadratic polynomial
REVERSE_WRIST_ROLL = False # Normal direction

# Calibration points:
# Upright:   155.8° → 0.0°
# Palm Down:   1.8° → -90.0°
# Pouring:   -52.8° → -180.0°
```

---

## Debug Output

When you run `run_robot_solver.py`, check this section:

```
🔄 WRIST ROTATION (Pouring):
   ├─ Mapping Method:      Polynomial (degree=2)
   ├─ Reverse Direction:    DISABLED
   └─ Calibration Points:
      ├─ Upright:   155.8° → 0.0°
      ├─ Palm Down: 1.8° → -90.0°
      └─ Pouring:   -52.8° → -180.0°
```

This confirms your settings are active.

---

## Finding Your Calibration Values

Run this to see your actual calibration data:

```bash
conda run -n lerobot python -c "
import pandas as pd
df = pd.read_csv('calib_data_smooth.csv')
print(f'Roll range: {df[\"roll\"].min():.1f}° to {df[\"roll\"].max():.1f}°')
print(f'Roll start: {df[\"roll\"].iloc[0]:.1f}°')
"
```

Use these values to update `calibration_mapping` if needed.
