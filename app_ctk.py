import os
import tkinter as tk
from tkinter import messagebox, filedialog

import customtkinter as ctk
from PIL import Image
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

# tvoji importi
from sort_visualizer import bubble_sort_visual
from binary_visualizer import binary_search_visual
from visualizer import visualize_and_run, animate_list_growth
from matrix_visualizer import show_matrix_heatmap, animate_matrix_multiplication
from list_lib import slice, splice, push
from basics_loader import load_basics
from advanced_prog_loader import load_advanced_programming
from advanced_math_loader import load_advanced_math


# lekcije i math library
from lessons import load_lessons
from math_loader import load_math_library


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.withdraw()  # sakrij glavni prozor dok splash traje

        self.title("Visual Toolbox – S. Velc")
        self.geometry("1000x650")
        self.minsize(900, 600)

        self.BASE = os.path.dirname(os.path.abspath(__file__))

        # ikona aplikacije
        try:
            self.iconbitmap(os.path.join(self.BASE, "qubit_icon.ico"))
        except Exception:
            print("Ikona nije pronađena, nastavljam bez nje...")

        # state
        self.current_key: str | None = None
        self.current_figure = None

        # lekcije i math teme
        self.lessons = {}
        try:
            self.lessons = load_lessons()
        except Exception as e:
            print("Greška pri učitavanju lekcija:", e)

        self.math_topics = load_math_library()
        self.basics_topics = load_basics()
        self.advanced_prog = load_advanced_programming()
        self.advanced_math = load_advanced_math()

        # GUI
        self._build_menu()
        self._build_layout()
        self.show_home()

    # =========================
    #  MENI BAR
    # =========================
    def _build_menu(self):
        menubar = tk.Menu(self)
        self.config(menu=menubar)

        # --- FILE ---
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Exit", command=self.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        # --- ALGORITHMS ---
        algo_menu = tk.Menu(menubar, tearoff=0)
        algorithms = [
            ("Animacija liste", "list"),
            ("Push", "push"),
            ("Splice", "splice"),
            ("Slice", "slice"),
            ("Bubble sort", "bubble"),
            ("Binary search", "binary"),
            ("Matrix heatmap", "matrix"),
            ("Matrix multiplication", "mult"),
        ]
        for label, key in algorithms:
            algo_menu.add_command(
                label=label,
                command=lambda k=key: self.select_algorithm(k),
            )
        menubar.add_cascade(label="Algoritmi", menu=algo_menu)

        # --- LESSONS (iz lessons/ .txt fajlova) ---
        lessons_menu = tk.Menu(menubar, tearoff=0)
        if self.lessons:
            for key, (title, body) in sorted(
                self.lessons.items(), key=lambda item: item[1][0].lower()
            ):
                lessons_menu.add_command(
                    label=title,
                    command=lambda k=key: self.show_lesson(k),
                )
        else:
            lessons_menu.add_command(label="Nema lekcija", state="disabled")
        menubar.add_cascade(label="Lessons", menu=lessons_menu)

        # --- MATH LIBRARY ---
        math_menu = tk.Menu(menubar, tearoff=0)
        if self.math_topics:
            for key, (title, text) in sorted(
                self.math_topics.items(), key=lambda item: item[1][0].lower()
            ):
                math_menu.add_command(
                    label=title,
                    command=lambda k=key: self.show_math_topic(k),
                )
        else:
            math_menu.add_command(label="Nema math tema", state="disabled")
        menubar.add_cascade(label="Math Library", menu=math_menu)

        # --- PROGRAMMING BASICS ---
        basics_menu = tk.Menu(menubar, tearoff=0)

        if self.basics_topics:
            for key, (title, body) in sorted(
                self.basics_topics.items(), key=lambda item: item[1][0].lower()
            ):
                basics_menu.add_command(
                    label=title,
                    command=lambda k=key: self.show_basics(k),
                )
        else:
            basics_menu.add_command(label="Nema osnovnih lekcija", state="disabled")

        menubar.add_cascade(label="Programming Basics", menu=basics_menu)

        # --- ADVANCED PROGRAMMING ---
        adv_prog_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Advanced Programming", menu=adv_prog_menu)

        if self.advanced_prog:
            for key, (title, _) in sorted(
                self.advanced_prog.items(), key=lambda item: item[1][0].lower()
            ):
                adv_prog_menu.add_command(
                    label=title, command=lambda k=key: self.show_adv_prog(k)
                )
        else:
            adv_prog_menu.add_command(
                label="Nema advanced programiranja", state="disabled"
            )

        # --- ADVANCED MATH ---
        adv_math_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Advanced Math", menu=adv_math_menu)

        if self.advanced_math:
            for key, (title, _) in sorted(
                self.advanced_math.items(), key=lambda item: item[1][0].lower()
            ):
                adv_math_menu.add_command(
                    label=title, command=lambda k=key: self.show_adv_math(k)
                )
        else:
            adv_math_menu.add_command(
                label="Nema advanced matematike", state="disabled"
            )

    # =========================
    #  LAYOUT
    # =========================
    def _build_layout(self):
        # gornji dio (input + info)
        self.top_frame = ctk.CTkFrame(self)
        self.top_frame.pack(fill="x", padx=10, pady=(10, 5))

        # label + input
        self.input_label = ctk.CTkLabel(
            self.top_frame, text="Unesi listu (npr. 1,5,3,2):"
        )
        self.input_label.grid(row=0, column=0, sticky="w", padx=5, pady=5)

        vcmd = (self.register(self.validate_input), "%P")
        self.input_field = ctk.CTkEntry(
            self.top_frame,
            width=350,
            validate="key",
            validatecommand=vcmd,
        )
        self.input_field.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        # dugme Pokreni
        self.run_button = ctk.CTkButton(
            self.top_frame,
            text="Pokreni",
            command=self.run_current_algorithm,
        )
        self.run_button.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        # label za odabrani algoritam
        self.current_algo_label = ctk.CTkLabel(
            self.top_frame,
            text="Trenutni algoritam: (nije odabran)",
            font=("Arial", 12),
        )
        self.current_algo_label.grid(
            row=2, column=0, columnspan=2, padx=5, pady=(5, 0), sticky="w"
        )

        self.top_frame.grid_columnconfigure(2, weight=1)

        # centralni content
        self.content_frame = ctk.CTkFrame(self)
        self.content_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        # footer
        self.footer = ctk.CTkLabel(
            self,
            text="© 2025  |  Made by Stjepan Velc",
            font=("Arial", 10),
        )
        self.footer.pack(side="bottom", pady=(0, 5))

    # =========================
    #  ABOUT & HELP
    # =========================
    def show_about(self):
        messagebox.showinfo(
            "O aplikaciji",
            "Visual Toolbox\n\nAutor: Stjepan Velc\nGUI: CustomTkinter + Matplotlib",
        )

    def show_shortcuts(self):
        text = (
            "Keyboard shortcuts (planirano):\n"
            "• Algoritmi biraš iz menija Algoritmi\n"
            "• Nakon unosa liste, klikni 'Pokreni'\n"
            "• Export grafova iz menija Export (PNG/PDF/SVG)\n"
            "• Lessons i Math Library otvaraš iz gornjeg menija\n"
        )
        messagebox.showinfo("Shortcuts", text)

    # =========================
    #  VALIDACIJA & PARSIRANJE
    # =========================
    def validate_input(self, value: str) -> bool:
        allowed = "0123456789,- "
        return all(ch in allowed for ch in value) or value == ""

    def parse_list_input(self):
        text = self.input_field.get().strip()
        if not text:
            return [1, 3, 2, 5, 7]

        parts = [p.strip() for p in text.split(",") if p.strip()]
        try:
            data = [int(p) for p in parts]
            return data
        except ValueError:
            messagebox.showerror(
                "Greška",
                "Neispravan unos!\nKoristi samo cijele brojeve odvojene zarezima (npr. 1,2,3).",
            )
            return None

    # =========================
    #  ČIŠĆENJE & HOME
    # =========================
    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.current_figure = None

    def show_home(self):
        self.clear_content()

        title = ctk.CTkLabel(
            self.content_frame,
            text="Visual Toolbox",
            font=("Arial", 30, "bold"),
        )
        title.pack(pady=20)

        subtitle = ctk.CTkLabel(
            self.content_frame,
            text=(
                "Interaktivni alat za učenje algoritama, struktura podataka i matematike.\n"
                "Odaberi algoritam, lekciju ili math temu iz gornjeg menija."
            ),
            font=("Arial", 14),
            justify="center",
        )
        subtitle.pack(pady=10)

    # =========================
    #  GRAF
    # =========================
    def show_plot(self, data):
        self.clear_content()

        graph_frame = ctk.CTkFrame(self.content_frame)
        graph_frame.pack(fill="both", expand=True, padx=10, pady=10)

        fig, ax = plt.subplots(figsize=(5, 3))
        ax.plot(data, marker="o")
        ax.set_title("Graf iz GUI-a")
        ax.set_xlabel("Index")
        ax.set_ylabel("Vrijednost")

        canvas = FigureCanvasTkAgg(fig, master=graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)

        self.current_figure = fig

    # =========================
    #  EXPORT GRAFA
    # =========================
    def export_figure(self, fmt: str):
        if self.current_figure is None:
            messagebox.showinfo("Export", "Nema aktivnog grafa za export.")
            return

        ext = fmt.lower()
        default_name = f"graph.{ext}"
        file_path = filedialog.asksaveasfilename(
            defaultextension=f".{ext}",
            filetypes=[(ext.upper(), f"*.{ext}"), ("All files", "*.*")],
            initialfile=default_name,
        )

        if not file_path:
            return

        try:
            self.current_figure.savefig(file_path)
            messagebox.showinfo("Export", f"Graf uspješno eksportovan u:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Export greška", str(e))

    # =========================
    #  ALGORITMI
    # =========================
    def select_algorithm(self, key: str):
        self.current_key = key
        name_map = {
            "list": "Animacija liste",
            "push": "Push",
            "splice": "Splice",
            "slice": "Slice",
            "bubble": "Bubble sort",
            "binary": "Binary search",
            "matrix": "Matrix heatmap",
            "mult": "Matrix multiplication",
        }
        naziv = name_map.get(key, key)
        self.current_algo_label.configure(text=f"Trenutni algoritam: {naziv}")

    def run_current_algorithm(self):
        if not self.current_key:
            messagebox.showinfo("Info", "Prvo odaberi algoritam iz menija Algoritmi.")
            return
        self.run_choice(self.current_key)

    def run_choice(self, key: str):
        data = None

        # sve osim matričnih koriste listu
        if key not in ("matrix", "mult"):
            data = self.parse_list_input()
            if data is None:
                return

        # algoritmi nad listom
        if key == "list":
            self.show_plot(data)
            animate_list_growth(data)

        elif key == "push":
            self.show_plot(data)
            visualize_and_run(push, data, 20)

        elif key == "splice":
            self.show_plot(data)
            visualize_and_run(splice, data, 1, 1, 99)

        elif key == "slice":
            self.show_plot(data)
            visualize_and_run(slice, data, 1, len(data))

        elif key == "bubble":
            self.show_plot(data)
            bubble_sort_visual(data)

        elif key == "binary":
            sorted_data = sorted(data)
            self.show_plot(sorted_data)
            binary_search_visual(sorted_data, sorted_data[0])

        # matrice
        elif key == "matrix":
            self.clear_content()
            show_matrix_heatmap([[1, 2], [3, 4]], "Matrica")

        elif key == "mult":
            self.clear_content()
            animate_matrix_multiplication([[1, 2], [3, 4]], [[2, 0], [1, 2]])

    # =========================
    #  LEKCIJE & MATH
    # =========================
    def show_lesson(self, key: str):
        if key not in self.lessons:
            messagebox.showerror("Lekcija", "Lekcija nije pronađena.")
            return

        title, body = self.lessons[key]
        self._show_text_view(title, body)

    def show_math_topic(self, key: str):
        if key not in self.math_topics:
            messagebox.showerror("Math", "Math tema nije pronađena.")
            return

        title, body = self.math_topics[key]
        self._show_text_view(title, body)

    def show_basics(self, key: str):
        if key not in self.basics_topics:
            messagebox.showerror("Basics", "Osnovna lekcija nije pronađena.")
            return

        title, content = self.basics_topics[key]
        self._show_text_view(title, content)

    def show_adv_prog(self, key: str):
        if key not in self.advanced_prog:
            messagebox.showerror("Advanced Programming", "Tema nije pronađena.")
            return

        title, body = self.advanced_prog[key]
        self._show_text_view(title, body)

    def show_adv_math(self, key: str):
        if key not in self.advanced_math:
            messagebox.showerror("Advanced Math", "Tema nije pronađena.")
            return

        title, body = self.advanced_math[key]
        self._show_text_view(title, body)

    def _show_text_view(self, title: str, body: str):
        self.clear_content()

        # ===== TOP BAR =====
        top_bar = ctk.CTkFrame(self.content_frame)
        top_bar.pack(fill="x", padx=20, pady=(20, 10))

        back_btn = ctk.CTkButton(
            top_bar, text="⟵ Nazad", width=90, command=self.show_home
        )
        back_btn.pack(side="left")

        title_lbl = ctk.CTkLabel(top_bar, text=title, font=("Arial", 22, "bold"))
        title_lbl.pack(side="left", padx=20)

        # ===== TEXT FRAME =====
        text_frame = ctk.CTkFrame(self.content_frame)
        text_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        textbox = ctk.CTkTextbox(
            text_frame,
            width=900,
            height=500,
            wrap="word",
            font=("Consolas", 16),
            corner_radius=10,
            border_width=2,
        )
        textbox.pack(fill="both", expand=True, padx=10, pady=10)

        # ---- Poboljšani razmaci u tekstu ----
        improved = []
        for line in body.split("\n"):
            stripped = line.strip()
            if stripped.startswith(
                (
                    "def ",
                    "class ",
                    "for ",
                    "while ",
                    "if ",
                    "elif ",
                    "else:",
                    "try:",
                    "except",
                )
            ):
                improved.append("")  # dodatni razmak prije koda

            improved.append(line)

        clean_text = "\n".join(improved)

        # ---- Insert sadržaja ----
        textbox.insert("1.0", clean_text)
        textbox.configure(state="disabled")

    # =========================
    #  SPLASH SCREEN
    # =========================
    def show_splash(self):
        splash = ctk.CTkToplevel(self)
        splash.title("Učitavanje...")
        splash.geometry("320x200")
        splash.resizable(False, False)

        ctk.CTkLabel(
            splash,
            text="Pokrećem Visual Toolbox...",
            font=("Arial", 16, "bold"),
        ).pack(pady=25)

        ctk.CTkLabel(
            splash,
            text="© 2025 Stjepan Velc",
            font=("Arial", 13),
        ).pack(pady=5)

        def finish():
            splash.destroy()
            self.deiconify()
            self.show_home()

        self.after(2000, finish)


if __name__ == "__main__":
    app = App()
    app.after(100, app.show_splash)
    app.mainloop()
