"""Operadores de mutación configurables."""
from config import GRID_LENGTH,GRID_WIDTH,TABLE_SIDE_CM,cm_to_cells
from models.table import Table
OPERATIONS=("move","relocate","activate","deactivate","group","separate","swap")

def mutate(individual,rng,operation=None):
    child=individual.clone(); op=operation or rng.choice(OPERATIONS); side=cm_to_cells(TABLE_SIDE_CM)
    active=[i for i,t in enumerate(child.tables) if t.active]; inactive=[i for i,t in enumerate(child.tables) if not t.active]
    if op=="move" and active:
        i=rng.choice(active); t=child.tables[i]; child.tables[i]=Table(max(0,min(GRID_WIDTH-side,t.x+rng.choice((-2,-1,1,2)))),max(0,min(GRID_LENGTH-side,t.y+rng.choice((-2,-1,1,2)))),True)
    elif op=="relocate" and active:
        i=rng.choice(active); child.tables[i]=Table(rng.randrange(GRID_WIDTH-side+1),rng.randrange(GRID_LENGTH-side+1),True)
    elif op=="activate" and inactive:
        i=rng.choice(inactive); child.tables[i]=Table(rng.randrange(GRID_WIDTH-side+1),rng.randrange(GRID_LENGTH-side+1),True)
    elif op=="deactivate" and active:
        child.tables[rng.choice(active)].active=False
    elif op=="group" and len(active)>=2:
        anchor,target=rng.sample(active,2); a=child.tables[anchor]; dx,dy=rng.choice(((side,0),(-side,0),(0,side),(0,-side))); child.tables[target]=Table(max(0,min(GRID_WIDTH-side,a.x+dx)),max(0,min(GRID_LENGTH-side,a.y+dy)),True)
    elif op=="separate" and active:
        i=rng.choice(active); t=child.tables[i]; child.tables[i]=Table(max(0,min(GRID_WIDTH-side,t.x+rng.choice((-side-1,side+1)))),max(0,min(GRID_LENGTH-side,t.y+rng.choice((-side-1,side+1)))),True)
    elif op=="swap" and len(active)>=2:
        a,b=rng.sample(active,2); ta,tb=child.tables[a],child.tables[b]; child.tables[a]=Table(tb.x,tb.y,True); child.tables[b]=Table(ta.x,ta.y,True)
    child.valid=False; return child
