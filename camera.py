import os
import sys
import cv2
import time
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

class HandCamera:
    def __init__(self):
        self.cap=cv2.VideoCapture(0,cv2.CAP_DSHOW)

        if not self.cap.isOpened():
            raise RuntimeError("Could not open camera")

        if getattr(sys,"frozen",False):
            base_dir=sys._MEIPASS
        else:
            base_dir=os.path.dirname(os.path.abspath(__file__))

        model_path=os.path.join(
            base_dir,
            "hand_landmarker.task"
        )

        if not os.path.exists(model_path):
            raise FileNotFoundError(
                f"Could not find hand_landmarker.task:\n{model_path}"
            )

        base_options=python.BaseOptions(
            model_asset_path=model_path
        )

        options=vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=0.5,
            min_hand_presence_confidence=0.5,
            min_tracking_confidence=0.5
        )

        self.detector=vision.HandLandmarker.create_from_options(
            options
        )

        self.last_timestamp=0

    def read(self):
        success,frame=self.cap.read()

        if not success:
            return None,None

        frame=cv2.flip(frame,1)

        rgb=cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        image=mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        timestamp=time.monotonic_ns()//1_000_000

        if timestamp<=self.last_timestamp:
            timestamp=self.last_timestamp+1

        self.last_timestamp=timestamp

        results=self.detector.detect_for_video(
            image,
            timestamp
        )

        if results.hand_landmarks:
            return frame,results.hand_landmarks[0]

        return frame,None

    def release(self):
        self.cap.release()
        self.detector.close()
        cv2.destroyAllWindows()