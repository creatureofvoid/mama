import time
import pydirectinput


pydirectinput.PAUSE = 0


class Controller:

    def key_down(self, key):
        pydirectinput.keyDown(key)

    def key_up(self, key):
        pydirectinput.keyUp(key)

    def press(self, key, duration=0.1):
        self.key_down(key)
        time.sleep(duration)
        self.key_up(key)