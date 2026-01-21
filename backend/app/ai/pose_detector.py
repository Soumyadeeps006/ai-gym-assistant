from typing import Dict, List, Optional, Tuple
import cv2
import mediapipe as mp
import numpy as np

class PoseDetector:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            smooth_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
    
    def detect_pose(self, frame: np.ndarray) -> Optional[Dict]:
        try:
            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Process the frame
            results = self.pose.process(rgb_frame)
            
            if not results.pose_landmarks:
                return None
            
            # Extract landmarks
            landmarks = []
            for landmark in results.pose_landmarks.landmark:
                landmarks.append({
                    'x': landmark.x,
                    'y': landmark.y,
                    'z': landmark.z,
                    'visibility': landmark.visibility
                })
            
            return {
                'landmarks': landmarks,
                'detected': True
            }
            
        except Exception as e:
            print(f"Error detecting pose: {e}")
            return None
    
    def draw_landmarks(self, frame: np.ndarray, landmarks: Dict) -> np.ndarray:
        try:
            if landmarks and landmarks.get('detected'):
                # Create a pose_landmarks object from our dictionary
                results = self.pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                if results.pose_landmarks:
                    self.mp_drawing.draw_landmarks(
                        frame,
                        results.pose_landmarks,
                        self.mp_pose.POSE_CONNECTIONS
                    )
            return frame
        except Exception as e:
            print(f"Error drawing landmarks: {e}")
            return frame
    
    def get_angle(self, point1: Tuple, point2: Tuple, point3: Tuple) -> float:
        try:
            # Convert to numpy arrays
            a = np.array(point1)
            b = np.array(point2)
            c = np.array(point3)
            
            # Calculate vectors
            ba = a - b
            bc = c - b
            
            # Calculate angle
            cosine_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
            angle = np.arccos(np.clip(cosine_angle, -1.0, 1.0))
            
            return np.degrees(angle)
        except Exception as e:
            print(f"Error calculating angle: {e}")
            return 0.0
    
    def get_landmark_coords(self, landmarks: Dict, landmark_id: int) -> Optional[Tuple]:
        try:
            if landmarks and landmarks.get('landmarks'):
                lm = landmarks['landmarks'][landmark_id]
                return (lm['x'], lm['y'], lm['z'])
            return None
        except Exception as e:
            print(f"Error getting landmark coords: {e}")
            return None
    
    def is_pose_stable(self, landmarks: Dict, threshold: float = 0.3) -> bool:
        try:
            if not landmarks or not landmarks.get('landmarks'):
                return False
            
            # Check visibility of key landmarks
            key_landmarks = [0, 11, 12, 23, 24]  # Nose, shoulders, hips
            for idx in key_landmarks:
                if landmarks['landmarks'][idx]['visibility'] < threshold:
                    return False
            
            return True
        except Exception as e:
            print(f"Error checking pose stability: {e}")
            return False
    
    def close(self):
        if self.pose:
            self.pose.close()

# Landmark indices for reference
POSE_LANDMARKS = {
    'NOSE': 0,
    'LEFT_SHOULDER': 11,
    'RIGHT_SHOULDER': 12,
    'LEFT_ELBOW': 13,
    'RIGHT_ELBOW': 14,
    'LEFT_WRIST': 15,
    'RIGHT_WRIST': 16,
    'LEFT_HIP': 23,
    'RIGHT_HIP': 24,
    'LEFT_KNEE': 25,
    'RIGHT_KNEE': 26,
    'LEFT_ANKLE': 27,
    'RIGHT_ANKLE': 28
}