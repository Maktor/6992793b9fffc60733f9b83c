import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_hickory_venn_diagram_v2():

    fig, ax = plt.subplots(figsize=(10, 10))

    fig.patch.set_facecolor('#E6E6E6')
    ax.set_facecolor('#E6E6E6')

    circle_settings = [
        {'center': (0.35, 0.6), 'radius': 0.35},  # Top Left
        {'center': (0.65, 0.6), 'radius': 0.35},  # Top Right
        {'center': (0.5, 0.35), 'radius': 0.35}   # Bottom
    ]

    for circle in circle_settings:
        c = patches.Circle(
            circle['center'],
            circle['radius'],
            linewidth=6,
            edgecolor='black',
            facecolor='none'
        )
        ax.add_patch(c)

    text_elements = [
        (0.24, 0.70, 'E', 'black', 35),
        (0.19, 0.60, 'H', 'black', 35),
        (0.28, 0.55, 'K', 'blue', 35),   # Previously X
        (0.22, 0.79, 'T', 'black', 35),

        (0.76, 0.74, 'Q', 'black', 35),
        (0.80, 0.61, 'C', 'black', 35),
        (0.71, 0.60, 'S', 'black', 35),
        (0.78, 0.80, 'O', 'black', 35),

        (0.54, 0.09, 'α', 'black', 40),
        (0.40, 0.14, 'λ', 'black', 40),
        (0.60, 0.19, 'β', 'black', 40),
        (0.46, 0.24, 'δ', 'green', 40),  # Previously σ

        (0.53, 0.75, 'P', 'black', 35),
        (0.47, 0.65, 'D', 'red', 35),    # Previously B
        (0.52, 0.58, 'G', 'black', 35),

        (0.33, 0.44, 'Δ', 'black', 40),
        (0.39, 0.32, 'Σ', 'black', 40),
        (0.26, 0.35, 'Λ', 'black', 40),

        (0.70, 0.45, 'θ', 'black', 40),
        (0.65, 0.32, 'ρ', 'black', 40),
        (0.75, 0.39, 'ξ', 'black', 40),

        # Center (Target)
        (0.50, 0.45, '?', 'black', 45)
    ]

    for x, y, char, color, size in text_elements:
        ax.text(
            x, y, char,
            color=color,
            fontsize=size,
            ha='center',
            va='center',
            fontfamily='serif',
            fontweight='bold'
        )

    # 4. Final Formatting
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off')

    # 5. Save/Show
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    create_hickory_venn_diagram_v2()
