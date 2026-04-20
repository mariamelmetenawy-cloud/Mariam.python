from typing import List, Tuple
from dataclasses import dataclass
Graph = List[List[int]]
EdgeList = List[Tuple[int, int]]
Individual = List[int]
@dataclass
class GAParams:

    popsize: int           
    maxigen: int           
    mutation_rate: float   
    tournament_size: int   