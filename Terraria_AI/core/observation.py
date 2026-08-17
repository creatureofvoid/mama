import cv2
import numpy as np


class ObservationProcessor:

    def __init__(self, width=128, height=72):
        self.width = width
        self.height = height

    def _remove_black_bottom(self, frame):
        """
        Убирает черную область снизу кадра,
        которая появляется из-за захвата окна Terraria.

        Мы ищем последнюю строку, которая содержит
        достаточно ненулевых пикселей.
        """

        # Средняя яркость каждой строки
        brightness = frame.mean(axis=(1, 2))

        # Строка считается частью игрового изображения,
        # если она не практически полностью черная.
        threshold = 8

        valid_rows = np.where(brightness > threshold)[0]

        if len(valid_rows) == 0:
            return frame

        last_valid_row = valid_rows[-1] + 1

        # Не позволяем случайно обрезать слишком много
        if last_valid_row < frame.shape[0] * 0.5:
            return frame

        return frame[:last_valid_row]

    def process(self, frame):
        """
        Преобразует screenshot Terraria
        в компактное наблюдение для нейросети.
        """

        # Убираем ненужную черную область снизу
        frame = self._remove_black_bottom(frame)

        # BGR -> RGB
        frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Изменяем размер до 128x72
        frame = cv2.resize(
            frame,
            (self.width, self.height),
            interpolation=cv2.INTER_AREA
        )

        # Нормализация 0..255 -> 0..1
        observation = frame.astype(
            np.float32
        ) / 255.0

        return observation