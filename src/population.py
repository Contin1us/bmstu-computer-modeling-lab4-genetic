import random

from src.config import (
    POPULATION_SIZE,
    DIMENSION,
    LOWER_BOUND,
    UPPER_BOUND
)


def create_population(population_size=None):

    if population_size is None:
        population_size = POPULATION_SIZE
            
    population = []

    for _ in range(population_size):
        individual = []

        for _ in range(DIMENSION):
            gene = random.uniform(LOWER_BOUND, UPPER_BOUND)
            individual.append(gene)

        population.append(individual)

    return population
