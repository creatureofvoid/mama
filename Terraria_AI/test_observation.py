from core.environment import GameEnvironment

import time


env = GameEnvironment()

print("Переключись в Terraria.")
print("Старт через 3 секунды...")

time.sleep(3)

observation = env.reset()

print()
print("=== OBSERVATION ===")
print("Shape:", observation.shape)
print("Type:", observation.dtype)
print("Min:", observation.min())
print("Max:", observation.max())

print()
print("Первые значения:")
print(observation.flatten()[:20])