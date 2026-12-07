"""Población inicial guiada."""
import random
from config import (GRID_LENGTH,GRID_WIDTH,INITIAL_ACTIVE_TABLES_MIN,
                    INITIAL_ACTIVE_TABLES_MAX,MAX_TABLE_GENES,TABLE_SIDE_CM,cm_to_cells)
from geometry.collision import intersects_any
from models.individual import Individual
from models.table import Table

def _forbidden(layout,queue_layout=None):
    return [*(o.area for o in layout.obstacles),*(d.clearance_area for d in layout.doors),
            *(a.area for a in layout.main_aisles),*((queue_layout.areas) if queue_layout else ())]

def random_individual(layout,rng,queue_layout=None):
    target=rng.randint(INITIAL_ACTIVE_TABLES_MIN,INITIAL_ACTIVE_TABLES_MAX)
    active=[]; forbidden=_forbidden(layout,queue_layout); side=cm_to_cells(TABLE_SIDE_CM)
    for _ in range(target*100):
        if len(active)>=target: break
        table=Table(rng.randrange(0,GRID_WIDTH-side+1),rng.randrange(0,GRID_LENGTH-side+1),True)
        if not intersects_any(table.area,forbidden) and not intersects_any(table.area,(t.area for t in active)):
            active.append(table)
    genes=active+[Table(0,0,False) for _ in range(MAX_TABLE_GENES-len(active))]
    return Individual(genes)

def create_population(size,layout,rng,queue_layout=None): return [random_individual(layout,rng,queue_layout) for _ in range(size)]
