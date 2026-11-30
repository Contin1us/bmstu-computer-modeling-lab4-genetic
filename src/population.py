import random

from src.config import (
    POPULATION_SIZE,
    DIMENSION,
    LOWER_BOUND,
    UPPER_BOUND
)


def create_population():
    population = []

    for _ in range(POPULATION_SIZE):
        individual = []

        for _ in range(DIMENSION):
            gene = random.uniform(LOWER_BOUND, UPPER_BOUND)
            individual.append(gene)

        population.append(individual)

    return population
