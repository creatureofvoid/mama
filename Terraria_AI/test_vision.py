import cv2
import time

from core.environment import GameEnvironment


env = GameEnvironment()

print("Переключись в Terraria.")
print("Старт через 3 секунды...")

time.sleep(3)

observation = env.reset()

# observation уже RGB и нормализован 0..1
image = (observation * 255).astype("uint8")

# RGB -> BGR для OpenCV
image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

cv2.imshow("AI Observation", image)

print("Нажми любую клавишу в окне AI Observation.")
cv2.waitKey(0)
cv2.destroyAllWindows()