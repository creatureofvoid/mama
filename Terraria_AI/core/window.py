import pygetwindow as gw


def find_terraria():
    windows = gw.getWindowsWithTitle("Terraria")

    if not windows:
        return None

    return windows[0]


if __name__ == "__main__":
    window = find_terraria()

    if window:
        print("Нашел окно!")
        print(window.title)
        print(window.left, window.top)
        print(window.width, window.height)
    else:
        print("Terraria не запущена.")