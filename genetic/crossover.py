"""Cruzamiento uniforme de genes de mesa."""
import random
from models.individual import Individual
from models.table import Table

def uniform_crossover(first,second,rng):
    if len(first.tables)!=len(second.tables): raise ValueError("Cromosomas incompatibles")
    child=[]
    for a,b in zip(first.tables,second.tables):
        source=a if rng.random()<0.5 else b
        child.append(Table(source.x,source.y,source.active))
    return Individual(child)
