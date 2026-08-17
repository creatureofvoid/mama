import time

from core.controller import Controller


controller = Controller()

print("Переключись в Terraria.")
print("Через 5 секунд начнется тест.")

time.sleep(5)

print("Иду влево...")
controller.press("a", 1)

time.sleep(1)

print("Иду вправо...")
controller.press("d", 1)

time.sleep(1)

print("Прыгаю...")
controller.press("space")

print("Тест завершен.")