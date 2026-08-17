import time

import torch

from core.environment import GameEnvironment
from core.model import TerrariaCNN


# ==========================================
# 1. Выбираем устройство
# ==========================================

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("Устройство:", device)

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))


# ==========================================
# 2. Создаем Environment
# ==========================================

env = GameEnvironment()

print()
print("Переключись в Terraria.")
print("Старт через 3 секунды...")

time.sleep(3)


# ==========================================
# 3. Получаем кадр Terraria
# ==========================================

observation = env.reset()

print()
print("Получено наблюдение:")
print("Shape:", observation.shape)


# ==========================================
# 4. NumPy -> PyTorch
# ==========================================

tensor = torch.from_numpy(observation)

# HWC -> CHW
tensor = tensor.permute(2, 0, 1)

# Добавляем batch
tensor = tensor.unsqueeze(0)

# Отправляем на RTX 3080
tensor = tensor.to(device)


print()
print("Tensor:")
print("Shape:", tensor.shape)
print("Device:", tensor.device)


# ==========================================
# 5. Создаем нейросеть
# ==========================================

model = TerrariaCNN(
    num_actions=4
)

model = model.to(device)

model.eval()

print()
print("Модель создана.")


# ==========================================
# 6. Пропускаем изображение через CNN
# ==========================================

with torch.no_grad():

    output = model(tensor)


print()
print("Выход нейросети:")
print("Shape:", output.shape)

print()
print("Logits:")
print(output)


# ==========================================
# 7. Получаем вероятности действий
# ==========================================

probabilities = torch.softmax(
    output,
    dim=1
)

actions = [
    "ничего",
    "влево",
    "вправо",
    "прыжок"
]

print()
print("Вероятности действий:")

for action, probability in zip(
    actions,
    probabilities[0]
):

    print(
        f"{action:10} "
        f"{probability.item():.3f}"
    )


# ==========================================
# 8. Выбираем самое вероятное действие
# ==========================================

action = torch.argmax(
    probabilities,
    dim=1
).item()

print()
print("Выбранное действие:", actions[action])