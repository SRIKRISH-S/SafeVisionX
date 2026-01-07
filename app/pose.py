import mediapipe as mp
import cv2

mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=False)

def detect_unsafe_posture(frame):
    image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(image_rgb)

    unsafe = False

    if results.pose_landmarks:
        landmarks = results.pose_landmarks.landmark

        head_y = landmarks[mp_pose.PoseLandmark.NOSE].y
        hip_y = landmarks[mp_pose.PoseLandmark.LEFT_HIP].y

        # If head is close to hip vertically → bending
        if head_y > hip_y - 0.1:
            unsafe = True

        # Draw skeleton
        mp.solutions.drawing_utils.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

    return unsafe, frame
