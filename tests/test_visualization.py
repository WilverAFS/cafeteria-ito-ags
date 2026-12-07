from genetic.algorithm import GeneticResult
from geometry.layout import CafeteriaLayout
from models.individual import Individual
from models.rectangle import Rectangle
from visualization.plot_solution import plot_solution

def test_final_plot_is_created(tmp_path):
    layout=CafeteriaLayout(Rectangle(0,0,30,30),(),(),())
    individual=Individual([],True,0,[])
    result=GeneticResult(individual,[(0,0)],[1],1,0,"max_generations",7,.01)
    destination=plot_solution(layout,individual,result,None,tmp_path/"solution.png")
    assert destination.exists() and destination.stat().st_size>0
