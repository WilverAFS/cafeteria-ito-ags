"""Reparación geométrica y funcional de individuos."""
from config import GRID_LENGTH, GRID_WIDTH, REPAIR_ATTEMPTS, TABLE_SIDE_CM, cm_to_cells
from geometry.accessibility import evaluate_accessibility
from geometry.furniture import evaluate_furniture
from models.table import Table


def repair(individual, layout, rng, queue_layout=None):
    reserved = queue_layout.areas if queue_layout else ()
    side = cm_to_cells(TABLE_SIDE_CM)
    seen: set[tuple[int, int]] = set()
    for table in individual.tables:
        key = (table.x, table.y)
        if table.active and key in seen:
            table.active = False
        elif table.active:
            seen.add(key)

    for _ in range(REPAIR_ATTEMPTS):
        furniture = evaluate_furniture(layout, individual.tables, reserved)
        bad = set(furniture.invalid_tables) | set(furniture.useless_tables)
        if not bad:
            accessibility = evaluate_accessibility(layout, individual.tables,
                                                   furniture, queue_layout)
            bad.update(chair.table_index for chair in accessibility.inaccessible_chairs)
            if not accessibility.main_aisle_connected:
                # Las mesas que intersectan el pasillo ya fueron rechazadas por
                # furniture; si aun falla, se elimina mobiliario progresivamente.
                bad.update(i for i, table in enumerate(individual.tables) if table.active)
        if not bad:
            individual._evaluation = (individual.signature(), furniture, accessibility)
            return individual

        changed = False
        for index in sorted(bad):
            original = individual.tables[index]
            for _ in range(10):
                candidate = Table(rng.randrange(GRID_WIDTH - side + 1),
                                  rng.randrange(GRID_LENGTH - side + 1), True)
                individual.tables[index] = candidate
                check = evaluate_furniture(layout, individual.tables, reserved)
                if index not in check.invalid_tables and index not in check.useless_tables:
                    changed = True
                    break
                individual.tables[index] = original
            else:
                individual.tables[index].active = False
                changed = True
        if not changed:
            break
    return individual
