import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import time

def animate_sort(data, frames, title="Sort animacija"):
    fig, ax = plt.subplots(figsize=(6, 4))

    def update(frame):
        ax.clear()
        ax.bar(range(len(frame)), frame)
        ax.set_title(title)
        ax.set_xlabel("Index")
        ax.set_ylabel("Vrijednost")
        ax.grid(axis="y", linestyle="--", alpha=0.5)

    ani = FuncAnimation(fig, update, frames=frames, interval=250)
    plt.tight_layout()
    plt.show()


def bubble_sort_visual(data):
    data = data.copy()
    frames = [data.copy()]

    for i in range(len(data)):
        for j in range(0, len(data)-i-1):
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]
            frames.append(data.copy())

    animate_sort(data, frames, "Bubble Sort")
    return data


def insertion_sort_visual(data):
    data = data.copy()
    frames = [data.copy()]

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0 and key < data[j]:
            data[j+1] = data[j]
            j -= 1
            frames.append(data.copy())

        data[j+1] = key
        frames.append(data.copy())

    animate_sort(data, frames, "Insertion Sort")
    return data


def selection_sort_visual(data):
    data = data.copy()
    frames = [data.copy()]

    for i in range(len(data)):
        min_idx = i
        for j in range(i+1, len(data)):
            if data[j] < data[min_idx]:
                min_idx = j

        data[i], data[min_idx] = data[min_idx], data[i]
        frames.append(data.copy())

    animate_sort(data, frames, "Selection Sort")
    return data
