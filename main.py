"""Interfaz de línea de comandos de la primera versión completa."""
import argparse
from pathlib import Path
from config import MAX_GENERATIONS, POPULATION_SIZE, STAGNATION_LIMIT
from experiments.runner import result_to_row, run_experiments, write_csv, write_json
from genetic.algorithm import run_genetic_algorithm
from geometry.layout import build_default_layout
from geometry.queue_generator import generate_valid_queues
from visualization.plot_solution import plot_solution


def _service_window(layout):
    return next(obstacle.area for obstacle in layout.obstacles if obstacle.kind == "service_window")


def _queue(layout, index):
    queues = generate_valid_queues(layout, _service_window(layout))
    if not queues:
        raise RuntimeError("No se encontró una configuración válida para la fila")
    if index < 0 or index >= len(queues):
        raise ValueError(f"Índice de fila inválido; existen {len(queues)} opciones")
    return queues[index], len(queues)


def optimize(args):
    layout = build_default_layout(); queue, total = _queue(layout, args.queue_index)
    result = run_genetic_algorithm(layout, queue, args.seed, args.population,
                                   args.generations, args.stagnation)
    plot_solution(layout, result.best, result, queue, args.output, args.show)
    row = result_to_row(result)
    write_json([row], args.metrics)
    print(f"Filas válidas disponibles: {total}")
    print(f"Resultado válido: {row.valid}")
    print(f"Sillas utilizables: {row.usable_chairs}")
    print(f"Mesas activas: {row.active_tables}")
    print(f"Aptitud: {result.best.fitness}")
    print(f"Generaciones: {row.generations}; mejor: {row.best_generation}")
    print(f"Semilla: {row.seed}; tiempo: {row.elapsed_seconds:.3f} s")
    print(f"Plano: {args.output}; métricas: {args.metrics}")


def experiment(args):
    layout = build_default_layout(); queue, _ = _queue(layout, args.queue_index)
    seeds = list(range(args.seed_start, args.seed_start + args.runs))
    results = run_experiments(layout, queue, seeds, args.population,
                              args.generations, args.stagnation)
    rows = [result_to_row(result) for result in results]
    write_csv(rows, args.csv); write_json(rows, args.json)
    best = max(results, key=lambda item: item.best.fitness)
    plot_solution(layout, best.best, best, queue, args.output, False)
    print(f"Experimentos: {len(rows)}; CSV: {args.csv}; JSON: {args.json}")
    print(f"Mejor solución: {best.best.fitness}; semilla: {best.seed}")


def parser():
    root = argparse.ArgumentParser(description="Optimizador de la cafetería del ITO")
    commands = root.add_subparsers(dest="command", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--population", type=int, default=POPULATION_SIZE)
    common.add_argument("--generations", type=int, default=MAX_GENERATIONS)
    common.add_argument("--stagnation", type=int, default=STAGNATION_LIMIT)
    common.add_argument("--queue-index", type=int, default=0)
    one = commands.add_parser("optimize", parents=[common])
    one.add_argument("--seed", type=int, default=0)
    one.add_argument("--output", default="outputs/mejor_solucion.png")
    one.add_argument("--metrics", default="outputs/metricas.json")
    one.add_argument("--show", action="store_true")
    one.set_defaults(handler=optimize)
    many = commands.add_parser("experiment", parents=[common])
    many.add_argument("--runs", type=int, default=5)
    many.add_argument("--seed-start", type=int, default=0)
    many.add_argument("--csv", default="outputs/experimentos.csv")
    many.add_argument("--json", default="outputs/experimentos.json")
    many.add_argument("--output", default="outputs/mejor_experimento.png")
    many.set_defaults(handler=experiment)
    return root


def main():
    args = parser().parse_args(); args.handler(args)

if __name__ == "__main__": main()
