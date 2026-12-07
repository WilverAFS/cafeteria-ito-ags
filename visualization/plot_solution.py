"""Visualización final de solución e historial del AGS."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle as RectanglePatch
from geometry.accessibility import evaluate_accessibility
from geometry.furniture import evaluate_furniture
from geometry.grid import Grid


def _draw_rectangle(ax, area, color, alpha=1.0, edge="black", style="-"):
    ax.add_patch(RectanglePatch((area.x, area.y), area.width, area.height,
                               facecolor=color, edgecolor=edge, alpha=alpha,
                               linestyle=style))


def plot_solution(layout, individual, result, queue_layout=None,
                  output_path="outputs/mejor_solucion.png", show=False):
    grid = Grid.from_layout(layout)
    furniture = evaluate_furniture(layout, individual.tables,
                                   queue_layout.areas if queue_layout else ())
    access = evaluate_accessibility(layout, individual.tables, furniture, queue_layout)
    figure, (ax, history_ax) = plt.subplots(1, 2, figsize=(16, 9),
                                            gridspec_kw={"width_ratios": [3, 2]})
    ax.imshow(grid.cells, origin="upper", cmap="Greys", alpha=0.28)
    for obstacle in layout.obstacles:
        _draw_rectangle(ax, obstacle.area, "#495057")
        ax.text(obstacle.area.x + obstacle.area.width / 2,
                obstacle.area.y + obstacle.area.height / 2,
                obstacle.name.replace("_", " "), ha="center", va="center",
                color="white", fontsize=6)
    for door in layout.doors:
        _draw_rectangle(ax, door.clearance_area, "#ffd166", .25, "#e09f3e", "--")
        _draw_rectangle(ax, door.area, "#2a9d8f")
    for aisle in layout.main_aisles:
        _draw_rectangle(ax, aisle.area, "#8ecae6", .2, "#219ebc", "--")
    if queue_layout:
        for block in queue_layout.blocks:
            _draw_rectangle(ax, block, "#f4a261", .65, "#e76f51")
    for index, table in enumerate(individual.tables):
        if table.active:
            _draw_rectangle(ax, table.area, "#8b5e34")
            ax.text(table.area.x + table.area.width/2, table.area.y + table.area.height/2,
                    f"M{index}", ha="center", va="center", color="white", fontsize=6)
    accessible = set(access.accessible_chairs)
    for chair in furniture.usable_chairs:
        color = "#43aa8b" if chair in accessible else "#d62828"
        _draw_rectangle(ax, chair.functional_area, color, .18, color, "--")
        _draw_rectangle(ax, chair.physical_area, color, .85)
    ax.set_xlim(0, layout.bounds.width); ax.set_ylim(layout.bounds.height, 0)
    ax.set_title("Mejor distribución encontrada")
    ax.set_xlabel("Ancho (celdas de 10 cm)"); ax.set_ylabel("Largo (celdas de 10 cm)")
    ax.legend(handles=[Patch(color="#495057", label="Obstáculos"),
                       Patch(color="#8ecae6", label="Pasillo principal"),
                       Patch(color="#f4a261", label="Fila"),
                       Patch(color="#8b5e34", label="Mesas"),
                       Patch(color="#43aa8b", label="Sillas utilizables")],
              loc="upper right", fontsize=8)
    generations = range(1, len(result.history) + 1)
    history_ax.plot(generations, [fitness[0] for fitness in result.history], marker="o")
    history_ax.set_title("Evolución de la mejor aptitud")
    history_ax.set_xlabel("Generación"); history_ax.set_ylabel("Sillas utilizables")
    history_ax.grid(True, alpha=.3)
    info = (f"Semilla: {result.seed}\nGeneraciones: {result.generations}\n"
            f"Mejor generación: {result.best_generation}\n"
            f"Sillas: {individual.usable_chairs}\nMesas: {individual.active_tables}\n"
            f"Aptitud: {individual.fitness}\nTiempo: {result.elapsed_seconds:.3f} s")
    history_ax.text(.03, .97, info, transform=history_ax.transAxes, va="top",
                    bbox={"boxstyle": "round", "facecolor": "white", "alpha": .85})
    destination = Path(output_path); destination.parent.mkdir(parents=True, exist_ok=True)
    figure.tight_layout(); figure.savefig(destination, dpi=170, bbox_inches="tight")
    if show: plt.show()
    plt.close(figure)
    return destination
