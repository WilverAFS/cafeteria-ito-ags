"""Máscaras transitables y conectividad mediante BFS."""
from collections import deque
from dataclasses import dataclass, field
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from config import SECONDARY_AISLE_WIDTH_CM, cm_to_cells
from geometry.furniture import FurnitureEvaluation
from geometry.layout import CafeteriaLayout
from models.chair import Chair, Side
from models.queue import QueueLayout
from models.rectangle import Rectangle
from models.table import Table

@dataclass
class AccessibilityEvaluation:
    accessible_chairs: list[Chair] = field(default_factory=list)
    inaccessible_chairs: list[Chair] = field(default_factory=list)
    violations: list[str] = field(default_factory=list)
    main_aisle_connected: bool = False

def _paint(mask: np.ndarray, area: Rectangle, value: bool) -> None:
    mask[max(0,area.y):max(0,area.bottom), max(0,area.x):max(0,area.right)] = value

def build_walkable_mask(layout, tables=None, furniture=None, queue=None):
    mask = np.ones((layout.bounds.height, layout.bounds.width), dtype=bool)
    for obstacle in layout.obstacles: _paint(mask, obstacle.area, False)
    for table in tables or []:
        if table.active: _paint(mask, table.area, False)
    if furniture:
        for chair in furniture.usable_chairs: _paint(mask, chair.physical_area, False)
    if queue:
        for block in queue.blocks: _paint(mask, block, False)
    return mask

def clearance_mask(walkable: np.ndarray, width: int) -> np.ndarray:
    """Máscara vectorizada: elimina el doble bucle Python de la Etapa 3."""
    if width <= 0: raise ValueError("El ancho debe ser positivo")
    result = np.zeros_like(walkable, dtype=bool)
    if width > min(walkable.shape): return result
    valid_windows = sliding_window_view(walkable, (width, width)).all(axis=(-1, -2))
    before = width // 2
    result[before:before+valid_windows.shape[0], before:before+valid_windows.shape[1]] = valid_windows
    return result

def _neighbors(point, shape):
    x,y=point; h,w=shape
    for nx,ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if 0<=nx<w and 0<=ny<h: yield nx,ny

def reachable_points(navigable, starts):
    queue=deque(p for p in starts if navigable[p[1],p[0]]); visited=set(queue)
    while queue:
        current=queue.popleft()
        for neighbor in _neighbors(current,navigable.shape):
            if neighbor not in visited and navigable[neighbor[1],neighbor[0]]:
                visited.add(neighbor); queue.append(neighbor)
    return visited

def _points_in_area(area, mask):
    return {(x,y) for y in range(max(0,area.y),min(mask.shape[0],area.bottom))
            for x in range(max(0,area.x),min(mask.shape[1],area.right)) if mask[y,x]}

def main_aisle_seed_points(layout,navigable):
    points=set()
    for aisle in layout.main_aisles: points.update(_points_in_area(aisle.area,navigable))
    return points

def chair_access_area(chair):
    a=chair.functional_area
    if chair.side==Side.NORTH: return Rectangle(a.x,a.y-1,a.width,1)
    if chair.side==Side.SOUTH: return Rectangle(a.x,a.bottom,a.width,1)
    if chair.side==Side.WEST: return Rectangle(a.x-1,a.y,1,a.height)
    return Rectangle(a.right,a.y,1,a.height)

def main_aisle_continuous(layout,walkable):
    primary=np.zeros_like(walkable,dtype=bool)
    for aisle in layout.main_aisles: _paint(primary,aisle.area,True)
    primary &= walkable
    doors=[d for d in layout.doors if d.external]
    if len(doors)<2: return False
    reached=reachable_points(primary,_points_in_area(doors[0].clearance_area,primary))
    return all(bool(reached&_points_in_area(d.clearance_area,primary)) for d in doors[1:])

def evaluate_accessibility(layout,tables,furniture,queue_layout=None):
    result=AccessibilityEvaluation(); walkable=build_walkable_mask(layout,tables,furniture,queue_layout)
    navigable=clearance_mask(walkable,cm_to_cells(SECONDARY_AISLE_WIDTH_CM))
    reached=reachable_points(navigable,main_aisle_seed_points(layout,navigable))
    result.main_aisle_connected=main_aisle_continuous(layout,walkable)
    if not result.main_aisle_connected: result.violations.append("El pasillo principal está interrumpido")
    for chair in furniture.usable_chairs:
        if _points_in_area(chair_access_area(chair),navigable)&reached: result.accessible_chairs.append(chair)
        else:
            result.inaccessible_chairs.append(chair)
            result.violations.append(f"Silla {chair.side.value} de mesa {chair.table_index} sin acceso secundario")
    return result
