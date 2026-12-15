from core.base_exercise import BaseExercise
class PushUpDetector(BaseExercise):
    
    UP_THRESHOLD = 160
    DOWN_THRESHOLD = 90
    MIN_VISIBILITY =0.7
    HIP_SAG_TOLERENCE = 0.08
    
    LEFT_SHOULDER = 11
    LEFT_ELBOW = 13
    LEFT_WRIST = 15
    RIGHT_SHOULDER =12
    RIGHT_ELBOW = 14
    RIGHT_WRIST = 16
    LEFT_HIP = 23
    RIGHT_HIP = 24
    LEFT_ANKLE = 27
    RIGHT_ANKLE = 28
    
    def __init__(self):
        super().__init__()
        
    def reset(self)->None:
        self.reps=0
        self.stage = None
        
    def process(self,landmarks):
        left_vis = landmarks[self.LEFT_ELBOW].visibility
        right_vis = landmarks[self.RIGHT_ELBOW].visibility
        
        if left_vis >= right_vis:
            shoulder_idx = self.LEFT_SHOULDER
            elbow_idx = self.LEFT_ELBOW
            wrist_idx = self.LEFT_WRIST
            hip_idx = self.LEFT_HIP
            ankle_idx = self.LEFT_ANKLE
        else :
            shoulder_idx = self.RIGHT_SHOULDER
            elbow_idx = self.RIGHT_ELBOW
            wrist_idx = self.RIGHT_WRIST
            hip_idx = self.RIGHT_HIP
            ankle_idx = self.RIGHT_ANKLE
    
        elbow_angle = self.calculate_angle(
            self.get_point(landmarks,shoulder_idx),
            self.get_point(landmarks,elbow_idx),
            self.get_point(landmarks,wrist_idx)
        )
        
        body_angle = self.calculate_angle(
            self.get_point(landmarks,shoulder_idx),
            self.get_point(landmarks,hip_idx),
            self.get_point(landmarks,ankle_idx)
        )
        
        shoulder_y = landmarks[shoulder_idx].y
        ankle_y = landmarks[ankle_idx].y
        hip_y = landmarks[hip_idx].y
        
        expected_hip_y = (shoulder_y+ankle_y)/2
        hip_deviation = expected_hip_y - hip_y
        
        key_landmark_visibility = landmarks[shoulder_idx].visibility >= self.MIN_VISIBILITY and landmarks[elbow_idx].visibility >= self.MIN_VISIBILITY and landmarks[wrist_idx].visibility >= self.MIN_VISIBILITY
        if key_landmark_visibility:
            if elbow_angle>= self.UP_THRESHOLD:
                self.stage = "UP"
            if elbow_angle <= self.DOWN_THRESHOLD and self.stage == "UP":
                self.stage = "DOWN"
                self.reps +=1
        
        if body_angle > 160 :
            body_alignment = "Straight"
        elif body_angle > 140 :
            body_alignment = "Slight Bend"
        else:
            body_alignment = "Poor Form"
            
        if  abs(hip_deviation) <= self.HIP_SAG_TOLERENCE:
            hip_status = "LEVEL"
        elif hip_deviation > self.HIP_SAG_TOLERENCE:
            hip_status = "SAGGING"
        else:
            hip_status = "PIKED UP"
            
        return {
            "reps":self.reps,
            "elbow_angle":int(elbow_angle),
            "body_alignment":body_alignment,
            "hip_status":hip_status
        }

        
