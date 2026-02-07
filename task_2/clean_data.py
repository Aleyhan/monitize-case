import pandas as pd
import numpy as np
from scipy.signal import savgol_filter
import os
import sys

# --- CONFIGURATION ---
INPUT_FILE = "calib_data.csv" # Input for calibration phase
INPUT_FILE_ACTION = "action_data.csv" # Input for action phase
OUTPUT_FILE_CALIB = "calib_data_smooth.csv"
OUTPUT_FILE_ACTION = "action_data_smooth.csv"

# === ENHANCED SMOOTHING PARAMETERS ===
# Primary smoothing: Savitzky-Golay filter
SMOOTHING_WINDOW_SIZE = 21  # Must be odd. Larger = smoother (21 recommended)
SMOOTHING_POLY_ORDER = 3     # Polynomial order (3=cubic fits curves better)

# Per-parameter optimization
POSITION_WINDOW = 25  # Heavy smoothing for stable tracking
POSITION_POLY = 3

ROLL_WINDOW = 15     # Medium smoothing to preserve quick rotations
ROLL_POLY = 2

PINCH_WINDOW = 11    # Light smoothing for responsive grasping
PINCH_POLY = 2

# --- Outlier/Jitter Thresholds ---
# If hand movement distance between frames exceeds this, it's considered an outlier.
MAX_DIST_THRESHOLD = 0.1 # Meters per frame (e.g., 10cm)
# If roll changes more than this per frame, it's an outlier.
MAX_ROLL_CHANGE_DEG = 15 # Degrees per frame

def clean_and_smooth_data(input_file, output_file):
    print(f"--- Processing: {input_file} ---")
    if not os.path.exists(input_file):
        print(f"❌ Error: {input_file} not found.")
        return False

    df = pd.read_csv(input_file)
    original_len = len(df)

    if original_len < 5:
        print("❌ Error: Not enough data frames to process.")
        return False

    # --- 1. OUTLIER REJECTION (The "Teleport" Fix) ---
    # Calculate Euclidean distance between consecutive rows
    df['dx'] = df['x'].diff().fillna(0)
    df['dy'] = df['y'].diff().fillna(0)
    df['dist'] = np.sqrt(df['dx']**2 + df['dy']**2)
    
    # Calculate roll change between consecutive frames
    df['droll'] = df['roll'].diff().fillna(0)
    
    # Create mask for realistic movement and roll change
    mask_dist = df['dist'] < MAX_DIST_THRESHOLD
    mask_roll = np.abs(df['droll']) < MAX_ROLL_CHANGE_DEG
    
    # Combine masks. Outliers are frames where movement or rotation is too fast.
    outlier_mask = ~(mask_dist & mask_roll)
    outlier_indices = df[outlier_mask].index

    # --- 2. MISSING DATA HANDLING (Interpolation) ---
    # Replace outliers with NaN, then interpolate linearly.
    # This maintains a continuous trajectory without jarring jumps.
    for col in ['x', 'y', 'z', 'roll', 'pinch']:
        df.loc[outlier_indices, col] = np.nan
    df.interpolate(method='linear', limit_direction='both', inplace=True)
    
    dropped_frames = original_len - len(df.dropna())
    if dropped_frames > 0:
        print(f"⚠️  Corrected {dropped_frames} outlier/missing frames via interpolation.")
    else:
        print("✅ No major tracking errors detected.")

    # --- 3. ENHANCED STATISTICAL SMOOTHING ---

    # Helper function to adjust window size
    def adjust_window(desired_window, data_length):
        """Adjust window size to be valid for Savgol filter."""
        if desired_window > data_length:
            desired_window = data_length if data_length % 2 != 0 else data_length - 1
        return max(3, desired_window)

    # Apply per-parameter optimized smoothing
    print(f"   Applying enhanced Savitzky-Golay smoothing...")

    # Position coordinates (x, y, z): Heavy smoothing for stable trajectories
    pos_window = adjust_window(POSITION_WINDOW, len(df))
    print(f"   ├─ Position (x,y,z): window={pos_window}, poly={POSITION_POLY}")
    for col in ['x', 'y', 'z']:
        try:
            df[col] = savgol_filter(df[col], pos_window, POSITION_POLY)
        except Exception as e:
            print(f"   │  ⚠️  Could not smooth {col}: {e}")

    # Roll angle: Medium smoothing to preserve responsiveness
    roll_window = adjust_window(ROLL_WINDOW, len(df))
    print(f"   ├─ Roll angle: window={roll_window}, poly={ROLL_POLY}")
    try:
        df['roll'] = savgol_filter(df['roll'], roll_window, ROLL_POLY)
    except Exception as e:
        print(f"   │  ⚠️  Could not smooth roll: {e}")

    # Pinch (gripper): Light smoothing for responsive grasping
    pinch_window = adjust_window(PINCH_WINDOW, len(df))
    print(f"   └─ Pinch (gripper): window={pinch_window}, poly={PINCH_POLY}")
    try:
        df['pinch'] = savgol_filter(df['pinch'], pinch_window, PINCH_POLY)
    except Exception as e:
        print(f"      ⚠️  Could not smooth pinch: {e}")

    print(f"   ✅ Enhanced smoothing complete!")

    # Save cleaned data
    df.to_csv(output_file, index=False)
    print(f"✅ Success! Smoothed data saved to {output_file}")
    return True

if __name__ == "__main__":
    clean_and_smooth_data(INPUT_FILE, OUTPUT_FILE_CALIB)
    clean_and_smooth_data(INPUT_FILE_ACTION, OUTPUT_FILE_ACTION)