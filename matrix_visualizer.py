import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

def show_matrix_heatmap(matrix, title="Matrica"):
    plt.figure(figsize=(5,5))
    plt.imshow(matrix, cmap="viridis")
    plt.colorbar()
    plt.title(title)
    plt.show()


def animate_matrix_multiplication(A, B):
    A = np.array(A)
    B = np.array(B)

    rows, common = A.shape
    common, cols = B.shape

    frames = []

    result = np.zeros((rows, cols))

    for i in range(rows):
        for j in range(cols):
            partial = []
            for k in range(common):
                result[i][j] += A[i][k] * B[k][j]
                frames.append(result.copy())

    animate_frames(frames, "Množenje matrica (step-by-step)")


def animate_frames(frames, title):
    fig, ax = plt.subplots(figsize=(5,5))

    def update(frame):
        ax.clear()
        ax.imshow(frame, cmap="viridis")
        ax.set_title(title)
        plt.tight_layout()

    ani = FuncAnimation(fig, update, frames=frames, interval=400)
    plt.show()
    plt.tight_layout()