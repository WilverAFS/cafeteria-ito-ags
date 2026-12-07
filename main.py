"""Punto de entrada de la primera etapa del proyecto."""

import argparse

from geometry.grid import CellType, Grid
from geometry.layout import build_default_layout, main_aisle_is_connected
from visualization.plot_layout import plot_layout


def main() -> None:
    parser = argparse.ArgumentParser(description="Plano base de la cafetería del ITO")
    parser.add_argument("--output", default="outputs/plano_etapa_1.png")
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()

    layout = build_default_layout()
    grid = Grid.from_layout(layout)
    plot_layout(layout, grid, output_path=args.output, show=args.show)

    print(f"Cuadrícula: {grid.shape[1]} x {grid.shape[0]} celdas")
    print(f"Obstáculos configurados: {len(layout.obstacles)}")
    print(f"Puertas configuradas: {len(layout.doors)}")
    print(f"Celdas reservadas de pasillo: {grid.count(CellType.MAIN_AISLE)}")
    print(f"Pasillo principal conectado: {main_aisle_is_connected(layout)}")
    print(f"Plano generado en: {args.output}")


if __name__ == "__main__":
    main()
