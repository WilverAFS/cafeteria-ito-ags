"""Selección por torneo."""
import random
from models.individual import Individual

def tournament_selection(population,rng,k=3):
    if not population: raise ValueError("La población no puede estar vacía")
    candidates=rng.sample(population,min(k,len(population)))
    return max(candidates,key=lambda i:i.fitness)
