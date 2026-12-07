"""Visualización del plano fijo y una distribución opcional de mobiliario."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Rectangle as RectanglePatch

from geometry.furniture import FurnitureEvaluation
from geometry.grid import Grid
from geometry.layout import CafeteriaLayout
from models.table import Table


def plot_layout(
    layout: CafeteriaLayout,
    grid: Grid,
    output_path: str | Path | None = None,
    show: bool = False,
    tables: list[Table] | None = None,
    evaluation: FurnitureEvaluation | None = None,
) -> None:
    colors = ["#ffffff", "#495057", "#ffd166", "#8ecae6", "#2a9d8f"]
    cmap = ListedColormap(colors)
    norm = BoundaryNorm([-0.5, 0.5, 1.5, 2.5, 3.5, 4.5], cmap.N)

    fig, ax = plt.subplots(figsize=(9, 10))
    ax.imshow(grid.cells, cmap=cmap, norm=norm, origin="upper")
    ax.set_title("Plano aproximado de la cafetería del ITO")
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

    if tables is not None:
        for index, table in enumerate(tables):
            if not table.active:
                continue
            color = "#d62828" if evaluation and index in evaluation.invalid_tables else "#8b5e34"
            area = table.area
            ax.add_patch(
                RectanglePatch((area.x, area.y), area.width, area.height,
                               facecolor=color, edgecolor="black", alpha=0.9)
            )
            ax.text(area.x + area.width / 2, area.y + area.height / 2,
                    f"M{index}", ha="center", va="center", color="white", fontsize=7)

    if evaluation is not None:
        for chair in evaluation.usable_chairs:
            functional = chair.functional_area
            physical = chair.physical_area
            ax.add_patch(
                RectanglePatch((functional.x, functional.y), functional.width,
                               functional.height, facecolor="#90be6d", alpha=0.25,
                               edgecolor="#2d6a4f", linestyle="--")
            )
            ax.add_patch(
                RectanglePatch((physical.x, physical.y), physical.width,
                               physical.height, facecolor="#43aa8b", alpha=0.85,
                               edgecolor="black")
            )

    if output_path is not None:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(path, dpi=160, bbox_inches="tight")
    if show:
        plt.show()
    plt.close(fig)
