from concurrent.futures import ProcessPoolExecutor
from model import make_weights
from main import main
import heapq
import random
import time

population_size = 50 ### must be even
if population_size % 2 != 0:
    raise ValueError

genome = []
genome_and_score = []
#weights_relu, weights_sigmoid, bias_sigmoid, bias_relu = genome

def uniform_crossover(p1, p2):
    if len(p1) != len(p2):
        raise ValueError

    children = []

    for a, b in zip(p1, p2):
        if isinstance(a, list):
            children.append(uniform_crossover(a, b))
        else:
            children.append(random.choice([a, b]))

    return children

def random_set_mutation(p):
    children = [[],[],p[-2].copy(),p[-1].copy()]
    for i in range(2):
        index = random.randint(0,len(p[i])-1)
        for j in range(len(p[i])):
            if j == index:
                weights = p[i][j].copy()
                k = random.randrange(len(weights))
                weights[k] = random.uniform(-1, 1)
                children[i].append(weights)
            else:
                children[i].append(p[i][j].copy())
    return children

def create_population(population_size):
    return [make_weights() for _ in range(population_size)]

def evaluate_population(population):
    with ProcessPoolExecutor(max_workers=3) as executor: ###8 fica muito quente
        results = list(executor.map(evaluate_one, population))
    return results

def select_parents(population_size, genome_and_score):
    parents = heapq.nlargest(population_size // 2, genome_and_score, key=lambda item: item[0])
    return [genome for score, genome in parents]

def make_next_generation(population_size, parents):
    generation = [parents[0]]  # elitismo

    while len(generation) < population_size:
        parent1, parent2 = random.sample(parents, 2)
        child = uniform_crossover(parent1, parent2)

        if random.random() < 0.1:
            child = random_set_mutation(child)

        generation.append(child)

    return generation

def evaluate_one(genome):
    return main(True, "curva_simples.png", True, genome), genome

def train(generations):
    population = create_population(population_size)

    for generation in range(generations):
        results = evaluate_population(population)
        parents = select_parents(population_size, results)
        population = make_next_generation(population_size, parents)

        print(generation)
        if generation+1 == generations:
            with open ("testes/o_maior_da_terra_dele.txt", "w") as f:
                f.write(str(parents[0]))

        time.sleep(30)

    return population

if __name__ == "__main__":
    train(250)
