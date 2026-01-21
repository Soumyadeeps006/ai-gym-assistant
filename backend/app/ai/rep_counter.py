from typing import Dict, Optional
from app.ai.pose_detector import PoseDetector, POSE_LANDMARKS

class RepCounter:
    def __init__(self, exercise_type: str):
        self.exercise_type = exercise_type.lower()
        self.rep_count = 0
        self.stage = None
        self.pose_detector = PoseDetector()
    
    def count_rep(self, landmarks: Dict) -> Dict:
        if self.exercise_type == "push-ups" or self.exercise_type == "pushups":
            return self._count_pushups(landmarks)
        elif self.exercise_type == "squats":
            return self._count_squats(landmarks)
        elif self.exercise_type == "lunges":
            return self._count_lunges(landmarks)
        elif self.exercise_type == "plank":
            return self._count_plank(landmarks)
        elif self.exercise_type == "burpees":
            return self._count_burpees(landmarks)
        else:
            return {"rep_count": self.rep_count, "stage": "unknown"}
    
    def _count_pushups(self, landmarks: Dict) -> Dict:
        try:
            # Get coordinates
            shoulder = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_SHOULDER'])
            elbow = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_ELBOW'])
            wrist = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_WRIST'])
            
            if not all([shoulder, elbow, wrist]):
                return {"rep_count": self.rep_count, "stage": self.stage or "ready"}
            
            # Calculate elbow angle
            angle = self.pose_detector.get_angle(shoulder, elbow, wrist)
            
            # Rep counting logic
            if angle > 160:
                self.stage = "up"
            if angle < 90 and self.stage == "up":
                self.stage = "down"
                self.rep_count += 1
            
            return {
                "rep_count": self.rep_count,
                "stage": self.stage or "ready",
                "angle": round(angle, 1)
            }
        except Exception as e:
            print(f"Error counting push-ups: {e}")
            return {"rep_count": self.rep_count, "stage": "error"}
    
    def _count_squats(self, landmarks: Dict) -> Dict:
        try:
            # Get coordinates
            hip = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_HIP'])
            knee = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_KNEE'])
            ankle = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_ANKLE'])
            
            if not all([hip, knee, ankle]):
                return {"rep_count": self.rep_count, "stage": self.stage or "ready"}
            
            # Calculate knee angle
            angle = self.pose_detector.get_angle(hip, knee, ankle)
            
            # Rep counting logic
            if angle > 160:
                self.stage = "up"
            if angle < 90 and self.stage == "up":
                self.stage = "down"
                self.rep_count += 1
            
            return {
                "rep_count": self.rep_count,
                "stage": self.stage or "ready",
                "angle": round(angle, 1)
            }
        except Exception as e:
            print(f"Error counting squats: {e}")
            return {"rep_count": self.rep_count, "stage": "error"}
    
    def _count_lunges(self, landmarks: Dict) -> Dict:
        try:
            # Get coordinates (left leg)
            hip = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_HIP'])
            knee = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_KNEE'])
            ankle = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_ANKLE'])
            
            if not all([hip, knee, ankle]):
                return {"rep_count": self.rep_count, "stage": self.stage or "ready"}
            
            # Calculate knee angle
            angle = self.pose_detector.get_angle(hip, knee, ankle)
            
            # Rep counting logic
            if angle > 140:
                self.stage = "up"
            if angle < 100 and self.stage == "up":
                self.stage = "down"
                self.rep_count += 1
            
            return {
                "rep_count": self.rep_count,
                "stage": self.stage or "ready",
                "angle": round(angle, 1)
            }
        except Exception as e:
            print(f"Error counting lunges: {e}")
            return {"rep_count": self.rep_count, "stage": "error"}
    
    def _count_plank(self, landmarks: Dict) -> Dict:
        try:
            # Get coordinates for body alignment
            shoulder = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_SHOULDER'])
            hip = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_HIP'])
            ankle = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_ANKLE'])
            
            if not all([shoulder, hip, ankle]):
                return {"rep_count": 0, "stage": "not detected", "holding": False}
            
            # Calculate body angle (should be close to 180 for good form)
            angle = self.pose_detector.get_angle(shoulder, hip, ankle)
            
            # Check if in plank position
            is_plank = 160 < angle < 200
            
            return {
                "rep_count": 0,
                "stage": "holding" if is_plank else "not in position",
                "holding": is_plank,
                "angle": round(angle, 1)
            }
        except Exception as e:
            print(f"Error tracking plank: {e}")
            return {"rep_count": 0, "stage": "error", "holding": False}
    
    def _count_burpees(self, landmarks: Dict) -> Dict:
        try:
            # Get key coordinates
            nose_y = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['NOSE'])[1]
            hip_y = self.pose_detector.get_landmark_coords(landmarks, POSE_LANDMARKS['LEFT_HIP'])[1]
            
            if nose_y is None or hip_y is None:
                return {"rep_count": self.rep_count, "stage": self.stage or "ready"}
            
            # Simple vertical position tracking
            vertical_position = nose_y
            
            # Rep counting logic (standing -> down -> standing)
            if vertical_position < 0.4:  # Standing
                self.stage = "up"
            if vertical_position > 0.7 and self.stage == "up":  # Down position
                self.stage = "down"
                self.rep_count += 1
            
            return {
                "rep_count": self.rep_count,
                "stage": self.stage or "ready",
                "position": "standing" if vertical_position < 0.5 else "down"
            }
        except Exception as e:
            print(f"Error counting burpees: {e}")
            return {"rep_count": self.rep_count, "stage": "error"}
    
    def reset(self):
        self.rep_count = 0
        self.stage = None
    
    def get_stats(self) -> Dict:
        return {
            "exercise": self.exercise_type,
            "rep_count": self.rep_count,
            "current_stage": self.stage or "ready"
        }