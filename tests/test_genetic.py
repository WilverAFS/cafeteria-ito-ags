import random
from genetic.algorithm import run_genetic_algorithm
from genetic.crossover import uniform_crossover
from genetic.mutation import mutate
from genetic.selection import tournament_selection
from geometry.layout import CafeteriaLayout
from models.individual import Individual
from models.rectangle import Rectangle
from models.table import Table

def simple_layout(): return CafeteriaLayout(Rectangle(0,0,90,100),(),(),())
def individual(chairs,tables,valid=True):
    genes=[Table(i*10,10,True) for i in range(tables)]+[Table(0,0,False) for _ in range(100-tables)]
    return Individual(genes,valid,chairs)

def test_invalid_is_worse_than_valid(): assert individual(100,1,False).fitness < individual(0,3,True).fitness
def test_tie_prefers_fewer_tables(): assert individual(8,2).fitness > individual(8,3).fitness
def test_tournament_returns_best_sample_when_k_covers_population():
    values=[individual(2,2),individual(5,2),individual(4,1)]
    assert tournament_selection(values,random.Random(1),3).fitness==(5,-2)
def test_uniform_crossover_keeps_length():
    child=uniform_crossover(individual(0,2),individual(0,3),random.Random(2)); assert len(child.tables)==100
def test_mutation_preserves_chromosome_length(): assert len(mutate(individual(0,3),random.Random(3),"move").tables)==100
def test_same_seed_is_reproducible():
    first=run_genetic_algorithm(simple_layout(),seed=7,population_size=6,max_generations=2,stagnation_limit=2)
    second=run_genetic_algorithm(simple_layout(),seed=7,population_size=6,max_generations=2,stagnation_limit=2)
    assert first.best.signature()==second.best.signature() and first.history==second.history
def test_repeated_evaluation_reuses_cache():
    from genetic.fitness import evaluate_individual
    from genetic.repair import repair
    layout=simple_layout(); rng=random.Random(4)
    candidate=individual(0,3)
    first=evaluate_individual(candidate,layout)
    assert candidate._evaluation is not None and candidate._evaluation[0]==candidate.signature()
    assert evaluate_individual(candidate,layout)==first
    repaired=repair(candidate,layout,rng)
    assert repaired._evaluation is not None and repaired._evaluation[0]==repaired.signature()
    assert evaluate_individual(repaired,layout)==repaired.fitness
def test_stops_by_max_generations():
    result=run_genetic_algorithm(simple_layout(),seed=5,population_size=6,max_generations=1,stagnation_limit=5)
    assert result.generations==1 and result.stop_reason=="max_generations"
def test_stops_by_stagnation():
    result=run_genetic_algorithm(simple_layout(),seed=5,population_size=4,max_generations=10,stagnation_limit=1)
    assert result.stop_reason=="stagnation"
