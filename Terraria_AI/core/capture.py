import cv2
import numpy as np
import mss

from core.window import find_terraria
from core.vision import Vision

class ScreenCapture:
    def __init__(self):
        self.sct = mss.mss()

    def grab(self):
        window = find_terraria()

        if window is None:
            return None

        monitor = {
            "top": window.top,
            "left": window.left,
            "width": window.width,
            "height": window.height,
        }

        frame = np.array(self.sct.grab(monitor))
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

        return frame


def main():
    capture = ScreenCapture()
    vision = Vision()

    while True:
        frame = capture.grab()

        if frame is None:
            continue

        frame = vision.process(frame)

        cv2.imshow("TerrariaAI Vision", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()