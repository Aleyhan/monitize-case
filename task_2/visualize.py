import mujoco
import mujoco.viewer
import pandas as pd
import numpy as np
import time
import os
import cv2
import json

XML_FILE = "assets/scene.xml" # Use scene.xml for better lighting and ground
CSV_FILE = "robot_commands.csv"
SAVE_VIDEO = True  # Set to True to save video
VIDEO_OUTPUT = "robot_simulation.mp4"  # Output video filename

# --- CAMERA CONFIGURATION ---
# Camera position relative to robot
CAMERA_AZIMUTH = -30.0      # Horizontal rotation (degrees): 0=front, 90=left, -90=right, 180=back
CAMERA_ELEVATION = -30.0    # Vertical angle (degrees): 0=horizontal, positive=up, negative=down
CAMERA_DISTANCE = 1.6      # Distance from lookat point (meters)

# Camera lookat point (where the camera is aimed)
CAMERA_LOOKAT_X = 0.0      # Target X position (forward from robot base)
CAMERA_LOOKAT_Y = 0.0      # Target Y position (left/right from robot base)
CAMERA_LOOKAT_Z = 0.3      # Target Z position (height from ground) - roughly shoulder height

def main():
    print("--- Phase 5: FPV Simulation ---")
    if not os.path.exists(XML_FILE):
        print(f"❌ Error: {XML_FILE} not found.")
        return
    if not os.path.exists(CSV_FILE):
        print(f"❌ Error: {CSV_FILE} not found. Run the solver first.")
        return

    model = mujoco.MjModel.from_xml_path(XML_FILE)
    data = mujoco.MjData(model)
    
    try:
        df = pd.read_csv(CSV_FILE)
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        return

    # --- Get Joint IDs from the MuJoCo Model ---
    # Map CSV column indices to MuJoCo qpos addresses
    # CSV: [joint_0, joint_1, joint_2, joint_3, joint_4, joint_5, joint_6, joint_7, joint_8]
    #      [Base,    Waist,    Shoulder, Elbow,    ForeArm,  WristAng, WristRot, L-Fngr,  R-Fngr ]
    # MuJoCo qpos: [waist, shoulder, elbow, forearm_roll, wrist_angle, wrist_rotate, left_finger, right_finger]
    # Note: CSV joint_0 is the fixed base (skip it!)

    try:
        waist_id = model.joint('waist').qposadr[0]
        shoulder_id = model.joint('shoulder').qposadr[0]
        elbow_id = model.joint('elbow').qposadr[0]
        forearm_roll_id = model.joint('forearm_roll').qposadr[0]
        wrist_angle_id = model.joint('wrist_angle').qposadr[0]
        wrist_rotate_id = model.joint('wrist_rotate').qposadr[0]
        left_finger_id = model.joint('left_finger').qposadr[0]
        right_finger_id = model.joint('right_finger').qposadr[0]

        print(f"✅ Joint Mapping Established:")
        print(f"   CSV joint_1 (Waist)        → qpos[{waist_id}]")
        print(f"   CSV joint_2 (Shoulder)     → qpos[{shoulder_id}]")
        print(f"   CSV joint_3 (Elbow)        → qpos[{elbow_id}]")
        print(f"   CSV joint_4 (Forearm Roll) → qpos[{forearm_roll_id}]")
        print(f"   CSV joint_5 (Wrist Angle)  → qpos[{wrist_angle_id}]")
        print(f"   CSV joint_6 (Wrist Rotate) → qpos[{wrist_rotate_id}] ← POURING ACTION")
        print(f"   CSV joint_7 (Left Finger)  → qpos[{left_finger_id}]")
        print(f"   CSV joint_8 (Right Finger) → qpos[{right_finger_id}]")
    except KeyError as e:
        print(f"❌ Error finding joint: {e}")
        return

    # Video recording setup
    video_writer = None
    renderer = None
    if SAVE_VIDEO:
        # Get renderer from model (match framebuffer size to avoid errors)
        # Framebuffer is 640x480, so we use those dimensions
        render_width = 640
        render_height = 480
        renderer = mujoco.Renderer(model, height=render_height, width=render_width)
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video_writer = cv2.VideoWriter(VIDEO_OUTPUT, fourcc, ASSUMED_FPS, (render_width, render_height))
        print(f"🎥 Video recording enabled: {VIDEO_OUTPUT} ({render_width}x{render_height})")
        print(f"📷 Camera position: azimuth={CAMERA_AZIMUTH}°, elevation={CAMERA_ELEVATION}°, distance={CAMERA_DISTANCE}m")
        print(f"   Lookat point: X={CAMERA_LOOKAT_X}m, Y={CAMERA_LOOKAT_Y}m, Z={CAMERA_LOOKAT_Z}m")

    with mujoco.viewer.launch_passive(model, data) as viewer:
        # Set camera position from configuration variables
        viewer.cam.azimuth = CAMERA_AZIMUTH
        viewer.cam.elevation = CAMERA_ELEVATION
        viewer.cam.distance = CAMERA_DISTANCE

        # Set camera lookat point (where the camera is aimed)
        viewer.cam.lookat[0] = CAMERA_LOOKAT_X  # Forward/backward
        viewer.cam.lookat[1] = CAMERA_LOOKAT_Y  # Left/right
        viewer.cam.lookat[2] = CAMERA_LOOKAT_Z  # Up/down (height)

        while viewer.is_running():
            print("   ▶️  Replaying robot commands...")
            frame_start = time.perf_counter()  # Track timing for accurate FPS
            for i, row in df.iterrows():
                if not viewer.is_running(): break

                # Get joint values from CSV
                joint_values = row.values

                # Map CSV joints to MuJoCo qpos by NAME (skip joint_0 which is fixed base)
                data.qpos[waist_id] = joint_values[1]          # CSV joint_1
                data.qpos[shoulder_id] = joint_values[2]       # CSV joint_2
                data.qpos[elbow_id] = joint_values[3]          # CSV joint_3
                data.qpos[forearm_roll_id] = joint_values[4]   # CSV joint_4
                data.qpos[wrist_angle_id] = joint_values[5]    # CSV joint_5
                data.qpos[wrist_rotate_id] = joint_values[6]   # CSV joint_6 ← WRIST ROTATION!
                data.qpos[left_finger_id] = joint_values[7]    # CSV joint_7
                data.qpos[right_finger_id] = joint_values[8]   # CSV joint_8

                # Apply symmetric gripper motion (override with opposite signs)
                grip_width = joint_values[7]  # Use left finger value as reference
                data.qpos[left_finger_id] = grip_width
                data.qpos[right_finger_id] = -grip_width

                mujoco.mj_forward(model, data)

                # Capture frame for video recording
                if SAVE_VIDEO and video_writer is not None and renderer is not None:
                    # Create and configure camera for this frame
                    render_cam = mujoco.MjvCamera()
                    render_cam.azimuth = CAMERA_AZIMUTH
                    render_cam.elevation = CAMERA_ELEVATION
                    render_cam.distance = CAMERA_DISTANCE
                    render_cam.lookat[0] = CAMERA_LOOKAT_X
                    render_cam.lookat[1] = CAMERA_LOOKAT_Y
                    render_cam.lookat[2] = CAMERA_LOOKAT_Z
                    # Update scene with configured camera
                    renderer.update_scene(data, camera=render_cam)
                    frame = renderer.render()
                    # Convert RGB to BGR for OpenCV
                    frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                    video_writer.write(frame_bgr)

                viewer.sync()

                # Adaptive timing: Sleep only the remaining time to maintain exact FPS
                target_time = frame_start + (i + 1) / ASSUMED_FPS  # When this frame should end
                current_time = time.perf_counter()
                remaining_time = target_time - current_time
                if remaining_time > 0:
                    time.sleep(remaining_time)
                # If remaining_time is negative, we're running slow - no sleep, catch up ASAP

            print("   🔄 Restarting in 2 seconds...")
            time.sleep(2.0)

    # Cleanup video writer
    if video_writer is not None:
        video_writer.release()
        print(f"✅ Video saved: {VIDEO_OUTPUT}")

if __name__ == "__main__":
    # Read actual video FPS from config file generated by extract_super.py
    try:
        with open('video_fps.json', 'r') as f:
            fps_config = json.load(f)
            ASSUMED_FPS = fps_config['fps']
        print(f"📹 Using actual video FPS: {ASSUMED_FPS:.2f}")
    except FileNotFoundError:
        ASSUMED_FPS = 60.0  # Fallback to default
        print(f"⚠️  video_fps.json not found, using default FPS: {ASSUMED_FPS}")
    main()