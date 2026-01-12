import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==================
#  STATIČKI GRAF
# ==================

def visualize_list(the_list, title="Stanje liste"):
    plt.figure(figsize=(6, 4))
    plt.bar(range(len(the_list)), the_list)
    plt.title(title)
    plt.xlabel("Index")
    plt.ylabel("Vrijednost")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()


def visualize_and_run(func, the_list, *args, **kwargs):
    """
    Pokreće funkciju nad listom, pokazuje stanje prije i poslije,
    i otvara grafikon.
    """
    print(f"\n--- Prije funkcije {func.__name__} ---")
    print(the_list)

    result = func(the_list, *args, **kwargs)

    print(f"--- Poslije funkcije {func.__name__} ---")
    print(the_list)

    visualize_list(the_list, f"Nakon {func.__name__}")

    return result


# ==================
#  ANIMACIJA LISTE
# ==================

def animate_list_growth(values, interval=250):
    """
    Prima listu 'values' i prikazuje animaciju njenog rasta.
    Svaki frame dodaje novi element.
    """
    fig, ax = plt.subplots(figsize=(6, 4))

    def update(frame):
        ax.clear()
        current = values[:frame+1]   # animiraj prvih frame elemenata
        ax.bar(range(len(current)), current)
        ax.set_title("Animacija rasta liste")
        ax.set_xlabel("Index")
        ax.set_ylabel("Vrijednost")
        ax.grid(axis="y", linestyle="--", alpha=0.5)

    ani = FuncAnimation(fig, update, frames=len(values), interval=interval)
    plt.tight_layout()
    plt.show()
