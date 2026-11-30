import random

from src.config import CROSSOVER_RATE


def crossover(parent1, parent2):
    # Проверяем, будет ли происходить скрещивание
    if random.random() > CROSSOVER_RATE:
        return parent1.copy(), parent2.copy()

    # Выбираем точку разделения хромосом
    point = random.randint(1, len(parent1) - 1)

    # Создаём первого потомка
    child1 = parent1[:point] + parent2[point:]

    # Создаём второго потомка
    child2 = parent2[:point] + parent1[point:]

    return child1, child2
