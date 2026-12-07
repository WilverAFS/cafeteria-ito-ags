"""Reparación determinista y por reubicación."""
from config import GRID_LENGTH,GRID_WIDTH,REPAIR_ATTEMPTS,TABLE_SIDE_CM,cm_to_cells
from geometry.furniture import evaluate_furniture
from models.table import Table

def repair(individual,layout,rng,queue_layout=None):
    reserved=queue_layout.areas if queue_layout else (); side=cm_to_cells(TABLE_SIDE_CM)
    # Duplicados exactos: conservar el primero.
    seen=set()
    for table in individual.tables:
        key=(table.x,table.y)
        if table.active and key in seen: table.active=False
        elif table.active: seen.add(key)
    for _ in range(REPAIR_ATTEMPTS):
        evaluation=evaluate_furniture(layout,individual.tables,reserved)
        bad=sorted(evaluation.invalid_tables|evaluation.useless_tables)
        if not bad: return individual
        changed=False
        for index in bad:
            for _ in range(10):
                candidate=Table(rng.randrange(GRID_WIDTH-side+1),rng.randrange(GRID_LENGTH-side+1),True)
                original=individual.tables[index]; individual.tables[index]=candidate
                check=evaluate_furniture(layout,individual.tables,reserved)
                if index not in check.invalid_tables and index not in check.useless_tables:
                    changed=True; break
                individual.tables[index]=original
            else:
                individual.tables[index].active=False; changed=True
        if not changed: break
    return individual
