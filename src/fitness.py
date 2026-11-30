import math


def rastrigin(individual):
    """
    Вычисляет значение функции Растригина
    для заданной особи.
    """

    result = 10 * len(individual)

    for gene in individual:
        result += gene ** 2 - 10 * math.cos(2 * math.pi * gene)

    return result
