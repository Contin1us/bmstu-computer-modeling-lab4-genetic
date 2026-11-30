import random

from src.config import MUTATION_RATE, LOWER_BOUND, UPPER_BOUND


def mutate(individual):
    # Создаём копию особи
    mutated = individual.copy()

    # Проверяем каждый ген отдельно
    for i in range(len(mutated)):

        # Проверяем вероятность мутации
        if random.random() < MUTATION_RATE:

            # Заменяем ген случайным значением
            mutated[i] = random.uniform(LOWER_BOUND, UPPER_BOUND)

    return mutated
