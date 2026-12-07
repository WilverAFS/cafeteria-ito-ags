"""Generación eficiente de filas, anclada al mostrador."""
from functools import lru_cache
from collections.abc import Iterable
from config import QUEUE_BLOCK_COUNT, QUEUE_BLOCK_SIDE_CM, cm_to_cells
from geometry.collision import intersects_any
from geometry.layout import CafeteriaLayout
from models.queue import QueueLayout
from models.rectangle import Rectangle
DIRECTIONS=((1,0),(-1,0),(0,1),(0,-1))

def _normalize(points):
    min_x=min(x for x,_ in points); min_y=min(y for _,y in points)
    return tuple(sorted((x-min_x,y-min_y) for x,y in points))

@lru_cache(maxsize=1)
def generate_path_shapes():
    shapes=set()
    def extend(path):
        if len(path)==QUEUE_BLOCK_COUNT:
            layout=QueueLayout(tuple(Rectangle(x,y,1,1) for x,y in set(path)))
            if layout.is_path(): shapes.add(_normalize(set(path)))
            return
        x,y=path[-1]
        for dx,dy in DIRECTIONS:
            p=(x+dx,y+dy)
            if p not in path: extend((*path,p))
    extend(((0,0),)); return tuple(sorted(shapes))

def place_shape(shape,origin_x,origin_y):
    side=cm_to_cells(QUEUE_BLOCK_SIDE_CM)
    return QueueLayout(tuple(Rectangle(origin_x+x*side,origin_y+y*side,side,side) for x,y in shape))

def endpoint_touches_counter(queue,counter): return any(e.touches_or_intersects(counter) for e in queue.endpoints())
def queue_touches_main_aisle(queue,layout): return any(b.touches_or_intersects(a.area) for b in queue.blocks for a in layout.main_aisles)

def validate_queue(queue,layout,counter,extra_forbidden=()):
    violations=[]
    if not queue.is_path(): return ["La fila no es una trayectoria válida de cuatro bloques"]
    if any(not b.is_inside(layout.bounds) for b in queue.blocks): violations.append("La fila sale de los límites")
    forbidden=(*(o.area for o in layout.obstacles if o.area!=counter),*(d.clearance_area for d in layout.doors),*(a.area for a in layout.main_aisles),*extra_forbidden)
    if any(intersects_any(b,forbidden) for b in queue.blocks): violations.append("La fila invade una región no permitida")
    if any(b.intersects(counter) for b in queue.blocks): violations.append("La fila invade el mostrador")
    if not endpoint_touches_counter(queue,counter): violations.append("Un extremo de la fila debe llegar al mostrador")
    if not queue_touches_main_aisle(queue,layout): violations.append("La fila no se conecta con el pasillo principal")
    return violations

def _candidate_origins(shape,counter,side):
    """Solo genera orígenes donde algún bloque puede tocar el mostrador."""
    origins=set()
    for sx,sy in shape:
        for x in range(counter.x-side+1,counter.right+1):
            origins.add((x-sx*side,counter.y-side-sy*side)); origins.add((x-sx*side,counter.bottom-sy*side))
        for y in range(counter.y-side+1,counter.bottom+1):
            origins.add((counter.x-side-sx*side,y-sy*side)); origins.add((counter.right-sx*side,y-sy*side))
    return origins

def generate_valid_queues(layout,counter,extra_forbidden=()):
    """Evita enumerar todo el plano: prueba solo posiciones ancladas al mostrador."""
    side=cm_to_cells(QUEUE_BLOCK_SIDE_CM); valid=[]; seen=set()
    for shape in generate_path_shapes():
        for x,y in _candidate_origins(shape,counter,side):
            queue=place_shape(shape,x,y); key=tuple(sorted(queue.blocks,key=lambda b:(b.x,b.y)))
            if key not in seen and not validate_queue(queue,layout,counter,extra_forbidden):
                seen.add(key); valid.append(queue)
    return valid
