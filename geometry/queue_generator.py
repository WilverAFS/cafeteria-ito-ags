"""Generación eficiente de filas, anclada a la ventana del mostrador."""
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

def endpoint_touches_service_window(queue,service_window): return any(e.touches_or_intersects(service_window) for e in queue.endpoints())
def queue_touches_main_aisle(queue,layout): return any(b.touches_or_intersects(a.area) for b in queue.blocks for a in layout.main_aisles)

def validate_queue(queue,layout,service_window,extra_forbidden=()):
    violations=[]
    if not queue.is_path(): return ["La fila no es una trayectoria válida de cuatro bloques"]
    if any(not b.is_inside(layout.bounds) for b in queue.blocks): violations.append("La fila sale de los límites")
    forbidden=(*(o.area for o in layout.obstacles if o.area!=service_window),*(d.clearance_area for d in layout.doors),*(a.area for a in layout.main_aisles),*extra_forbidden)
    if any(intersects_any(b,forbidden) for b in queue.blocks): violations.append("La fila invade una región no permitida")
    if any(b.intersects(service_window) for b in queue.blocks): violations.append("La fila invade la ventana del mostrador")
    if not endpoint_touches_service_window(queue,service_window): violations.append("Un extremo de la fila debe llegar a la ventana del mostrador")
    if not queue_touches_main_aisle(queue,layout): violations.append("La fila no se conecta con el pasillo principal")
    return violations

def _candidate_origins(shape,service_window,side):
    """Solo genera orígenes donde algún bloque puede tocar la ventana del mostrador."""
    origins=set()
    for sx,sy in shape:
        for x in range(service_window.x-side+1,service_window.right+1):
            origins.add((x-sx*side,service_window.y-side-sy*side)); origins.add((x-sx*side,service_window.bottom-sy*side))
        for y in range(service_window.y-side+1,service_window.bottom+1):
            origins.add((service_window.x-side-sx*side,y-sy*side)); origins.add((service_window.right-sx*side,y-sy*side))
    return origins

def generate_valid_queues(layout,service_window,extra_forbidden=()):
    """Evita enumerar todo el plano: prueba solo posiciones ancladas a la ventana del mostrador."""
    side=cm_to_cells(QUEUE_BLOCK_SIDE_CM); valid=[]; seen=set()
    for shape in generate_path_shapes():
        for x,y in _candidate_origins(shape,service_window,side):
            queue=place_shape(shape,x,y); key=tuple(sorted(queue.blocks,key=lambda b:(b.x,b.y)))
            if key not in seen and not validate_queue(queue,layout,service_window,extra_forbidden):
                seen.add(key); valid.append(queue)
    return valid
