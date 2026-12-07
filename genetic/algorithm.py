"""Ciclo completo del Algoritmo Genético Simple y métricas de ejecución."""
from dataclasses import dataclass
import random
from time import perf_counter
from config import (CROSSOVER_RATE, ELITE_COUNT, MAX_GENERATIONS, MUTATION_RATE,
                    POPULATION_SIZE, STAGNATION_LIMIT, TOURNAMENT_SIZE)
from genetic.crossover import uniform_crossover
from genetic.fitness import evaluate_individual
from genetic.mutation import mutate
from genetic.population import create_population
from genetic.repair import repair
from genetic.selection import tournament_selection

@dataclass
class GeneticResult:
    best: object
    history: list[tuple[int, int]]
    valid_individuals_history: list[int]
    generations: int
    best_generation: int
    stop_reason: str
    seed: int
    elapsed_seconds: float


def run_genetic_algorithm(layout, queue_layout=None, seed=0,
                          population_size=POPULATION_SIZE,
                          max_generations=MAX_GENERATIONS,
                          stagnation_limit=STAGNATION_LIMIT):
    if population_size < 2:
        raise ValueError("La población debe contener al menos dos individuos")
    start = perf_counter()
    rng = random.Random(seed)
    population = create_population(population_size, layout, rng, queue_layout)
    for individual in population:
        repair(individual, layout, rng, queue_layout)
        evaluate_individual(individual, layout, queue_layout)

    best = max(population, key=lambda item: item.fitness).clone()
    best_generation = 0
    history: list[tuple[int, int]] = []
    valid_history: list[int] = []
    stagnant = 0

    for generation in range(1, max_generations + 1):
        population.sort(key=lambda item: item.fitness, reverse=True)
        next_population = [item.clone() for item in population[:min(ELITE_COUNT, population_size)]]
        while len(next_population) < population_size:
            first = tournament_selection(population, rng, TOURNAMENT_SIZE)
            second = tournament_selection(population, rng, TOURNAMENT_SIZE)
            child = uniform_crossover(first, second, rng) if rng.random() < CROSSOVER_RATE else first.clone()
            if rng.random() < MUTATION_RATE:
                child = mutate(child, rng)
            repair(child, layout, rng, queue_layout)
            evaluate_individual(child, layout, queue_layout)
            next_population.append(child)
        population = next_population
        current = max(population, key=lambda item: item.fitness)
        history.append(current.fitness)
        valid_history.append(sum(item.valid for item in population))
        if current.fitness > best.fitness:
            best = current.clone()
            best_generation = generation
            stagnant = 0
        else:
            stagnant += 1
        if stagnant >= stagnation_limit:
            return GeneticResult(best, history, valid_history, generation,
                                 best_generation, "stagnation", seed,
                                 perf_counter() - start)

    return GeneticResult(best, history, valid_history, max_generations,
                         best_generation, "max_generations", seed,
                         perf_counter() - start)
