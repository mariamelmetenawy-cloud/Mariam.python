import random
from utlis import fitness, selection, crossover, mutation
from models import Graph, EdgeList, Individual, GAParams


def genetic(edges: EdgeList, n: int, color: int, params: GAParams) -> tuple[Individual, bool]:
    """
    input:  edges  – precomputed edge list (EdgeList)
            n      – number of nodes (int)
            color  – number of colors to attempt (int)
            params – GA hyperparameters (GAParams)
    output: tuple  – (best individual found, True if valid coloring was found)
    """
    population = [
        [random.randint(1, color) for _ in range(n)]
        for _ in range(params.popsize)
    ]
    generation = 0
    fittestindiv = min(population, key=lambda ind: fitness(edges, ind))
    bestfit = fitness(edges, fittestindiv)
    while bestfit != 0 and generation < params.maxigen:
        generation += 1
        population = selection(population, edges, params.tournament_size)
        random.shuffle(population)
        newpop = [list(fittestindiv)]                          # elitism: carry best forward
        for i in range(0, len(population) - 1, 2):
            child1, child2 = crossover(population[i], population[i + 1])
            newpop.append(child1)
            newpop.append(child2)
        newpop = newpop[:params.popsize]
        for individual in newpop[1:]:                          # skip the elite
            mutation(individual, params.mutation_rate, color)
        population = newpop
        fittestindiv = min(population, key=lambda ind: fitness(edges, ind))
        bestfit = fitness(edges, fittestindiv)
    return fittestindiv, bestfit == 0


def solve(graph: Graph, params: GAParams) -> tuple[Individual | None, int, EdgeList]:
    """
    input:  graph  – adjacency matrix (Graph)
            params – GA hyperparameters (GAParams)
    output: tuple  – (best coloring found or None, minimum colors used, edge list)
    """
    n = len(graph)
    edges: EdgeList = [(i, j) for i in range(n) for j in range(i + 1, n) if graph[i][j] == 1]
    max_degree = max((sum(graph[i]) for i in range(n)), default=0)
    upper = max_degree + 1
    lo, hi = 2, upper
    best_coloring, best_k = None, upper
    while lo <= hi:
        mid = (lo + hi) // 2
        result, ok = genetic(edges, n, mid, params)
        if ok:
            best_coloring, best_k = result, mid
            hi = mid - 1
        else:
            lo = mid + 1
    return best_coloring, best_k, edges
