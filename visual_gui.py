import tkinter as tk
from tkinter import ttk

# tvoji moduli
from list_lib import slice, splice, push
from visualizer import visualize_and_run, animate_list_growth
from sort_visualizer import (
    bubble_sort_visual,
    insertion_sort_visual,
    selection_sort_visual
)
from binary_visualizer import binary_search_visual
from matrix_visualizer import (
    show_matrix_heatmap,
    animate_matrix_multiplication
)


# ----------------------------
# GUI APP
# ----------------------------

class VisualApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Algoritamski Vizualni Toolbox")
        self.geometry("500x550")
        self.resizable(False, False)

        title = tk.Label(self, text="Vizualizacije Algoritama", font=("Arial", 18))
        title.pack(pady=10)

        # Frame za dugmiće
        self.frame = tk.Frame(self)
        self.frame.pack(pady=20)

        # Dodaj dugmad
        self.add_buttons()

    def add_buttons(self):
        # LIST GRAPH
        ttk.Button(
            self.frame, text="Animacija liste (growth)",
            command=lambda: animate_list_growth([1, 3, 2, 5, 7, 10])
        ).pack(fill="x", pady=5)

        ttk.Button(
            self.frame, text="Push vizualizacija",
            command=lambda: visualize_and_run(push, [1, 2, 3], 10, 20)
        ).pack(fill="x", pady=5)

        ttk.Button(
            self.frame, text="Splice vizualizacija",
            command=lambda: visualize_and_run(splice, [1, 2, 3, 4, 5], 2, 1, 99)
        ).pack(fill="x", pady=5)

        ttk.Button(
            self.frame, text="Slice vizualizacija",
            command=lambda: visualize_and_run(slice, [1, 2, 3, 4, 5], 1, 4)
        ).pack(fill="x", pady=5)

        # SORTOVI
        ttk.Button(
            self.frame, text="Bubble Sort animacija",
            command=lambda: bubble_sort_visual([9, 4, 6, 2, 8, 1])
        ).pack(fill="x", pady=5)

        ttk.Button(
            self.frame, text="Insertion Sort animacija",
            command=lambda: insertion_sort_visual([9, 4, 6, 2, 8, 1])
        ).pack(fill="x", pady=5)

        ttk.Button(
            self.frame, text="Selection Sort animacija",
            command=lambda: selection_sort_visual([9, 4, 6, 2, 8, 1])
        ).pack(fill="x", pady=5)

        # BINARY SEARCH
        ttk.Button(
            self.frame, text="Binary Search animacija",
            command=lambda: binary_search_visual([1, 3, 4, 6, 7, 8, 10], 7)
        ).pack(fill="x", pady=5)

        # MATRICE
        ttk.Button(
            self.frame, text="Matrix Heatmap",
            command=lambda: show_matrix_heatmap([[1, 2], [3, 4]], "Matrica A")
        ).pack(fill="x", pady=5)

        ttk.Button(
            self.frame, text="Multiplikacija matrica (animacija)",
            command=lambda: animate_matrix_multiplication(
                [[1, 2], [3, 4]],
                [[2, 0], [1, 2]]
            )
        ).pack(fill="x", pady=5)


# ----------------------------
# START
# ----------------------------

if __name__ == "__main__":
    app = VisualApp()
    app.mainloop()
