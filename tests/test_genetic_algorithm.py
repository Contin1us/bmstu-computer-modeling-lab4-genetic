
from src.fitness import rastrigin
from src.population import create_population
from src.config import (
    POPULATION_SIZE,
    DIMENSION,
    LOWER_BOUND,
    UPPER_BOUND
)
from main import run_genetic_algorithm


def test_rastrigin_global_minimum():
    # Проверяем глобальный минимум функции Растригина
    assert rastrigin([0, 0]) == 0


def test_population_size():
    # Проверяем количество особей в популяции
    population = create_population()

    assert len(population) == POPULATION_SIZE


def test_individual_dimension():
    # Проверяем количество генов в каждой особи
    population = create_population()

    for individual in population:
        assert len(individual) == DIMENSION


def test_gene_bounds():
    # Проверяем, что все гены находятся в заданных границах
    population = create_population()

    for individual in population:
        for gene in individual:
            assert LOWER_BOUND <= gene <= UPPER_BOUND


def test_genetic_algorithm():
    # Проверяем работу генетического алгоритма
    best_individual, history = run_genetic_algorithm(
        generations=5
    )

    assert len(best_individual) == DIMENSION
    assert len(history) == 6
    assert rastrigin(best_individual) >= 0
