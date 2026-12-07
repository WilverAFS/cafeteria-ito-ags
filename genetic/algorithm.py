"""Ciclo completo del Algoritmo Genético Simple."""
from dataclasses import dataclass
import random
from config import (CROSSOVER_RATE,ELITE_COUNT,MAX_GENERATIONS,MUTATION_RATE,
                    POPULATION_SIZE,STAGNATION_LIMIT,TOURNAMENT_SIZE)
from genetic.crossover import uniform_crossover
from genetic.fitness import evaluate_individual
from genetic.mutation import mutate
from genetic.population import create_population
from genetic.repair import repair
from genetic.selection import tournament_selection

@dataclass
class GeneticResult:
    best: object
    history: list[tuple[int,int]]
    generations: int
    stop_reason: str
    seed: int

def run_genetic_algorithm(layout,queue_layout=None,seed=0,population_size=POPULATION_SIZE,
                          max_generations=MAX_GENERATIONS,stagnation_limit=STAGNATION_LIMIT):
    rng=random.Random(seed); population=create_population(population_size,layout,rng,queue_layout)
    for individual in population: repair(individual,layout,rng,queue_layout); evaluate_individual(individual,layout,queue_layout)
    history=[]; best=max(population,key=lambda i:i.fitness).clone(); stagnant=0
    for generation in range(1,max_generations+1):
        population.sort(key=lambda i:i.fitness,reverse=True)
        next_population=[i.clone() for i in population[:ELITE_COUNT]]
        while len(next_population)<population_size:
            a=tournament_selection(population,rng,TOURNAMENT_SIZE); b=tournament_selection(population,rng,TOURNAMENT_SIZE)
            child=uniform_crossover(a,b,rng) if rng.random()<CROSSOVER_RATE else a.clone()
            if rng.random()<MUTATION_RATE: child=mutate(child,rng)
            repair(child,layout,rng,queue_layout); evaluate_individual(child,layout,queue_layout); next_population.append(child)
        population=next_population; current=max(population,key=lambda i:i.fitness)
        history.append(current.fitness)
        if current.fitness>best.fitness: best=current.clone(); stagnant=0
        else: stagnant+=1
        if stagnant>=stagnation_limit:
            return GeneticResult(best,history,generation,"stagnation",seed)
    return GeneticResult(best,history,max_generations,"max_generations",seed)
