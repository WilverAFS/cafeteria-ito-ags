"""Evaluación inicial de aptitud."""

from models.individual import Individual


def evaluate_fitness(individual: Individual) -> tuple[int, int]:
    return individual.fitness
