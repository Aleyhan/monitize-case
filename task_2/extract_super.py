import cv2
import pandas as pd
import numpy as np
import mediapipe as mp
import mediapipe.python.solutions.hands as mp_hands
import mediapipe.python.solutions.drawing_utils as mp_drawing
import mediapipe.python.solutions.drawing_styles as mp_drawing_styles
import os
import json

# Video recording settings
SAVE_VIDEO = True  # Set to True to save processed videos
OUTPUT_CALIB_VIDEO = "calibration_processed.mp4"
OUTPUT_ACTION_VIDEO = "action_processed.mp4"

def get_hand_metrics(landmarks):
    wrist = np.array([landmarks.landmark[0].x, landmarks.landmark[0].y, landmarks.landmark[0].z])
    thumb_tip = np.array([landmarks.landmark[4].x, landmarks.landmark[4].y, landmarks.landmark[4].z])
    index_tip = np.array([landmarks.landmark[8].x, landmarks.landmark[8].y, landmarks.landmark[8].z])
    middle_knuckle = np.array([landmarks.landmark[9].x, landmarks.landmark[9].y, landmarks.landmark[9].z])

    raw_pinch = np.linalg.norm(thumb_tip - index_tip)
    palm_size = np.linalg.norm(wrist - middle_knuckle)
    normalized_pinch = raw_pinch / (palm_size if palm_size > 0.001 else 0.001)

    index_base = np.array([landmarks.landmark[5].x, landmarks.landmark[5].y, landmarks.landmark[5].z])
    pinky_base = np.array([landmarks.landmark[17].x, landmarks.landmark[17].y, landmarks.landmark[17].z])
    palm_vector = pinky_base - index_base
    roll_angle_deg = np.degrees(np.arctan2(palm_vector[1], palm_vector[0]))

    # Scale Z by 1,000,000 to make it more readable (converts meters to "micrometer units")
    z_scaled = wrist[2] * 1_000_000

    return {'x': wrist[0], 'y': wrist[1], 'z': z_scaled, 'pinch': normalized_pinch, 'roll': roll_angle_deg}

def process_video(video_path, output_csv, label, output_video=None):
    mp_hands_instance = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
    cap = cv2.VideoCapture(video_path)

    # Get video properties
    fps = float(cap.get(cv2.CAP_PROP_FPS))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # Save the actual FPS to a config file for other scripts to use
    with open('video_fps.json', 'w') as f:
        json.dump({'fps': fps}, f)
    print(f"✅ Saved video FPS ({fps:.2f}) to video_fps.json")

    # Setup video writer if output path provided
    video_writer = None
    if SAVE_VIDEO and output_video:
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video_writer = cv2.VideoWriter(output_video, fourcc, fps, (width, height))
        print(f"🎥 Will save video to: {output_video}")

    data = []
    frame_count = 0

    print(f"🎬 Processing {label}: {video_path}")
    while cap.isOpened():
        success, frame = cap.read()
        if not success: break
        frame_count += 1

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = mp_hands_instance.process(frame_rgb)

        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            metrics = get_hand_metrics(hand_landmarks)
            data.append(metrics)

            # Display live data on screen
            y_offset = 30
            line_height = 25

            # Mode label
            cv2.putText(frame, f"MODE: {label}", (10, int(y_offset)),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            y_offset += line_height * 1.5

            # Frame counter
            cv2.putText(frame, f"Frame: {frame_count}", (10, int(y_offset)),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            y_offset += line_height

            # Position data
            cv2.putText(frame, f"Position X: {metrics['x']:.4f}", (10, int(y_offset)),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 200, 255), 1)
            y_offset += line_height
            cv2.putText(frame, f"Position Y: {metrics['y']:.4f}", (10, int(y_offset)),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 200, 255), 1)
            y_offset += line_height
            cv2.putText(frame, f"Position Z: {metrics['z']:.4f}", (10, int(y_offset)),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 200, 255), 1)
            y_offset += line_height

            # Roll angle
            roll_color = (255, 100, 100) if metrics['roll'] > 0 else (100, 255, 100)
            cv2.putText(frame, f"Roll: {metrics['roll']:.1f}°", (10, int(y_offset)),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, roll_color, 1)
            y_offset += line_height

            # Pinch (gripper)
            pinch_color = (255, 255, 100) if metrics['pinch'] < 0.5 else (100, 255, 255)
            cv2.putText(frame, f"Pinch: {metrics['pinch']:.3f}", (10, int(y_offset)),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, pinch_color, 1)

        else:
            # No hand detected
            cv2.putText(frame, f"MODE: {label}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, f"Frame: {frame_count}", (10, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            cv2.putText(frame, "NO HAND DETECTED", (10, int(90)),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        # Write frame to video if recording
        if video_writer is not None:
            video_writer.write(frame)

        cv2.imshow('Vision Extractor', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    if video_writer is not None:
        video_writer.release()
        print(f"✅ Saved video: {output_video}")
    if data: pd.DataFrame(data).to_csv(output_csv, index=False)
    print(f"✅ Saved {output_csv} ({len(data)} frames)")

if __name__ == "__main__":
    # Define your two parts here
    process_video("calibration.mp4", "calib_data.csv", "CALIBRATION",
                  output_video=OUTPUT_CALIB_VIDEO if SAVE_VIDEO else None)
    process_video("action.mp4", "action_data.csv", "ACTION_SIMULATION",
                  output_video=OUTPUT_ACTION_VIDEO if SAVE_VIDEO else None)
    cv2.destroyAllWindows()