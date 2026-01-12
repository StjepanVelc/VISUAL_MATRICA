import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def binary_search_visual(sorted_list, target):
    frames = []
    left, right = 0, len(sorted_list)-1

    while left <= right:
        mid = (left + right) // 2

        # spremi frame (list, left, mid, right)
        frames.append((sorted_list.copy(), left, mid, right))

        if sorted_list[mid] == target:
            break
        elif sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    animate_binary(frames, target)


def animate_binary(frames, target):
    fig, ax = plt.subplots(figsize=(8,4))

    def update(frame):
        arr, left, mid, right = frame
        ax.clear()

        colors = []
        for i in range(len(arr)):
            if i == mid:
                colors.append("red")
            elif left <= i <= right:
                colors.append("yellow")
            else:
                colors.append("lightgray")

        ax.bar(range(len(arr)), arr, color=colors)
        ax.set_title(f"Binary Search → Tražim: {target}")
        ax.set_xlabel("Index")
        ax.set_ylabel("Vrijednost")
        ax.grid(axis="y", linestyle="--", alpha=0.5)

    ani = FuncAnimation(fig, update, frames=frames, interval=600)
    plt.tight_layout()
    plt.show()
