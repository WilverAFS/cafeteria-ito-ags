"""Evaluación integral y aptitud jerárquica."""
from geometry.accessibility import evaluate_accessibility
from geometry.furniture import evaluate_furniture
from models.individual import Individual

def evaluate_individual(individual,layout,queue_layout=None):
    signature = individual.signature()
    cached = individual._evaluation
    if cached is not None and cached[0] == signature:
        _, furniture, accessibility = cached
    else:
        reserved=queue_layout.areas if queue_layout else ()
        furniture=evaluate_furniture(layout,individual.tables,reserved)
        accessibility=evaluate_accessibility(layout,individual.tables,furniture,queue_layout)
        individual._evaluation = (signature, furniture, accessibility)
    violations=[*furniture.violations,*accessibility.violations]
    # Solo se cuentan sillas geométricamente válidas y accesibles.
    individual.usable_chairs=len(accessibility.accessible_chairs)
    individual.violations=violations
    individual.valid=(not furniture.invalid_tables and not furniture.useless_tables
                      and not accessibility.inaccessible_chairs and accessibility.main_aisle_connected)
    return individual.fitness

def evaluate_fitness(individual): return individual.fitness
