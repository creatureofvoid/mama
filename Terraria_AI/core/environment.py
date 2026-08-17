import time

from core.capture import ScreenCapture
from core.controller import Controller
from core.observation import ObservationProcessor


class GameEnvironment:

    def __init__(self):

        self.capture = ScreenCapture()
        self.controller = Controller()
        self.observation_processor = ObservationProcessor()

    def reset(self):

        time.sleep(0.5)

        frame = self.capture.grab()

        observation = self.observation_processor.process(frame)

        return observation

    def step(self, action):

        self._execute_action(action)

        time.sleep(0.1)

        frame = self.capture.grab()

        observation = self.observation_processor.process(frame)

        reward = 0.0
        done = False

        info = {}

        return observation, reward, done, info

    def _execute_action(self, action):

        if action == 0:

            pass

        elif action == 1:

            self.controller.press("a", 0.1)

        elif action == 2:

            self.controller.press("d", 0.1)

        elif action == 3:

            self.controller.press("space")

        else:

            raise ValueError(
                f"Неизвестное действие: {action}"
            )