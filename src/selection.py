import random

from src.fitness import rastrigin


def select_parent(population):
    # Случайно выбираем трех кандидатов
    candidates = random.sample(population, 3)

    # Находим кандидата с наименьшим значением функции
    best = min(candidates, key=rastrigin)

    return best
