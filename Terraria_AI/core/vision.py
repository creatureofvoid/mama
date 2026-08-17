import cv2
import time


class Vision:
    def __init__(self):
        self.last_time = time.time()

    def process(self, frame):
        current_time = time.time()

        fps = 1 / (current_time - self.last_time)
        self.last_time = current_time

        cv2.putText(
            frame,
            f"FPS: {fps:.1f}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2,
        )

        return frame