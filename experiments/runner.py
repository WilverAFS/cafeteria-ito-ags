"""Ejecución de múltiples semillas y exportación de métricas."""
from dataclasses import asdict, dataclass
import csv
import json
from pathlib import Path
from statistics import mean
from genetic.algorithm import GeneticResult, run_genetic_algorithm

@dataclass(frozen=True)
class ExperimentRow:
    seed: int
    valid: bool
    usable_chairs: int
    active_tables: int
    generations: int
    best_generation: int
    stop_reason: str
    elapsed_seconds: float
    last_valid_individuals: int


def result_to_row(result: GeneticResult) -> ExperimentRow:
    return ExperimentRow(
        seed=result.seed,
        valid=result.best.valid,
        usable_chairs=result.best.usable_chairs,
        active_tables=result.best.active_tables,
        generations=result.generations,
        best_generation=result.best_generation,
        stop_reason=result.stop_reason,
        elapsed_seconds=result.elapsed_seconds,
        last_valid_individuals=(result.valid_individuals_history[-1]
                                if result.valid_individuals_history else 0),
    )


def run_experiments(layout, queue_layout, seeds, population_size, max_generations,
                    stagnation_limit):
    return [run_genetic_algorithm(layout, queue_layout, seed, population_size,
                                  max_generations, stagnation_limit)
            for seed in seeds]


def summary(rows: list[ExperimentRow]) -> dict:
    if not rows:
        return {"runs": 0}
    valid = [row for row in rows if row.valid]
    return {
        "runs": len(rows),
        "valid_runs": len(valid),
        "best_usable_chairs": max((row.usable_chairs for row in valid), default=0),
        "average_usable_chairs": mean(row.usable_chairs for row in valid) if valid else 0,
        "average_elapsed_seconds": mean(row.elapsed_seconds for row in rows),
    }


def write_csv(rows: list[ExperimentRow], path: str | Path) -> Path:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(ExperimentRow.__dataclass_fields__)
    with destination.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)
    return destination


def write_json(rows: list[ExperimentRow], path: str | Path) -> Path:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = {"summary": summary(rows), "runs": [asdict(row) for row in rows]}
    destination.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return destination
