import random
from typing import List, Tuple
from models import EdgeList, Individual

def fitness(edges: EdgeList, individual: Individual) -> int:
    violations = 0
    for u, v in edges:
        if individual[u] == individual[v]:
            violations += 1
    return violations

def selection(population: List[Individual], edges: EdgeList, tournament_size: int) -> List[Individual]:
    selected = []
    for _ in range(len(population)):
        aspirants = random.sample(population, tournament_size)
        winner = min(aspirants, key=lambda ind: fitness(edges, ind))
        selected.append(list(winner))
    return selected

def crossover(parent1: Individual, parent2: Individual) -> Tuple[Individual, Individual]:
    if len(parent1) < 2:
        return list(parent1), list(parent2)
    
    point = random.randint(1, len(parent1) - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2

def mutation(individual: Individual, mutation_rate: float, color_count: int):
    for i in range(len(individual)):
        if random.random() < mutation_rate:
            individual[i] = random.randint(1, color_count)