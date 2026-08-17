import cv2

from core.environment import GameEnvironment


env = GameEnvironment()

print("Переключись в Terraria.")
print("Через 3 секунды начнется тест.")

import time
time.sleep(3)


# Получаем первое наблюдение
observation = env.reset()

print("Первый кадр получен!")
print("Размер кадра:", observation.shape)


# Показываем кадр
cv2.imshow("Environment", observation)


# Даем агенту несколько действий
print("Иду влево...")
observation, reward, done, info = env.step(1)

cv2.imshow("Environment", observation)

time.sleep(1)


print("Иду вправо...")
observation, reward, done, info = env.step(2)

cv2.imshow("Environment", observation)

time.sleep(1)


print("Прыгаю...")
observation, reward, done, info = env.step(3)

cv2.imshow("Environment", observation)


print()
print("Тест завершен.")
print("Нажми любую клавишу в окне Environment.")

cv2.waitKey(0)
cv2.destroyAllWindows()