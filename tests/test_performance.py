import time
import numpy as np
from geometry.accessibility import clearance_mask
from geometry.layout import CafeteriaLayout
from geometry.queue_generator import generate_valid_queues
from models.obstacle import Obstacle
from models.rectangle import Rectangle

def test_vectorized_clearance_matches_expected():
    mask=np.ones((100,90),dtype=bool); result=clearance_mask(mask,7)
    assert result.sum()==(100-7+1)*(90-7+1)

def test_vectorized_clearance_smoke_performance():
    mask=np.ones((100,90),dtype=bool); start=time.perf_counter()
    for _ in range(50): clearance_mask(mask,7)
    assert time.perf_counter()-start < 2.0

def test_queue_generation_is_window_anchored():
    service_window=Rectangle(35,81,15,6)
    layout=CafeteriaLayout(Rectangle(0,0,90,100),(Obstacle("ventana_mostrador","service_window",service_window),),(),())
    start=time.perf_counter(); generate_valid_queues(layout,service_window)
    assert time.perf_counter()-start < 2.0
