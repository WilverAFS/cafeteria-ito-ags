"""Visualización preliminar del plano fijo, sin mesas ni sillas."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap

from geometry.grid import CellType, Grid
from geometry.layout import CafeteriaLayout


def plot_layout(
    layout: CafeteriaLayout,
    grid: Grid,
    output_path: str | Path | None = None,
    show: bool = False,
) -> None:
    colors = ["#ffffff", "#495057", "#ffd166", "#8ecae6", "#2a9d8f"]
    cmap = ListedColormap(colors)
    norm = BoundaryNorm([-0.5, 0.5, 1.5, 2.5, 3.5, 4.5], cmap.N)

    fig, ax = plt.subplots(figsize=(9, 10))
    ax.imshow(grid.cells, cmap=cmap, norm=norm, origin="upper")
    ax.set_title("Plano aproximado de la cafetería del ITO - Etapa 1")
    ax.set_xlabel("Ancho (celdas de 10 cm)")
    ax.set_ylabel("Largo (celdas de 10 cm)")
    ax.set_xlim(0, layout.bounds.width)
    ax.set_ylim(layout.bounds.height, 0)
    ax.grid(which="both", color="#dddddd", linewidth=0.2)

    for obstacle in layout.obstacles:
        ax.text(
            obstacle.area.x + obstacle.area.width / 2,
            obstacle.area.y + obstacle.area.height / 2,
            obstacle.name.replace("_", " "),
            ha="center",
            va="center",
            color="white",
            fontsize=7,
        )

    if output_path is not None:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(path, dpi=160, bbox_inches="tight")
    if show:
        plt.show()
    plt.close(fig)
