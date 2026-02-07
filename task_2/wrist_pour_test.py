import mujoco
import mujoco.viewer
import numpy as np
import time
import os

# --- CONFIGURATION ---
XML_FILE = "assets/scene.xml"

# The action pose (Waist, Shoulder, Elbow, ForearmRoll, WristAngle, WristRotate)
# We put the arm out in front so you can see the wrist clearly.
ACTION_POSE = {
    'waist': 0.0,
    'shoulder': -0.4, 
    'elbow': 0.8,
    'forearm_roll': 0.0,
    'wrist_angle': 0.0,
}

# Test Angles for Joint 6 (Wrist Rotate)
TEST_ANGLES = [
    (90, "HOLDING POSITION (Thumb Up)"),
    (0, "NEUTRAL POSITION"),
    (-90, "POURING POSITION (Thumb Down)"),
    (-120, "EXTREME POUR"),
]

def main():
    if not os.path.exists(XML_FILE):
        print(f"❌ Error: {XML_FILE} not found.")
        return

    model = mujoco.MjModel.from_xml_path(XML_FILE)
    data = mujoco.MjData(model)

    # 1. Identify Joint Indices
    # Based on your previous logs: 
    # 1: waist, 2: shoulder, 3: elbow, 4: forearm_roll, 5: wrist_angle, 6: wrist_rotate
    try:
        w_rot_idx = model.joint('wrist_rotate').id
        w_ang_idx = model.joint('wrist_angle').id
        f_roll_idx = model.joint('forearm_roll').id
        elb_idx = model.joint('elbow').id
        sho_idx = model.joint('shoulder').id
    except:
        # Fallback to hardcoded indices if names differ
        sho_idx, elb_idx, f_roll_idx, w_ang_idx, w_rot_idx = 2, 3, 4, 5, 6

    with mujoco.viewer.launch_passive(model, data) as viewer:
        print("--- Wrist Rotation Test ---")
        
        # Step 1: Move to Action Pose
        print("Moving to Action Pose...")
        data.qpos[sho_idx] = ACTION_POSE['shoulder']
        data.qpos[elb_idx] = ACTION_POSE['elbow']
        data.qpos[f_roll_idx] = ACTION_POSE['forearm_roll']
        data.qpos[w_ang_idx] = ACTION_POSE['wrist_angle']
        
        mujoco.mj_forward(model, data)
        viewer.sync()
        time.sleep(2.0)

        while viewer.is_running():
            for deg, label in TEST_ANGLES:
                if not viewer.is_running(): break
                
                print(f"Testing: {deg}° - {label}")
                
                # Update only the Wrist Rotate joint
                data.qpos[w_rot_idx] = np.radians(deg)
                
                # Physics update
                mujoco.mj_forward(model, data)
                viewer.sync()
                
                # Hold for 2 seconds to inspect
                time.sleep(2.0)

if __name__ == "__main__":
    main()
