from src.fitness import rastrigin


def select_next_generation(population, offspring, population_size):
    # Объединяем старую популяцию и потомков
    combined = population + offspring

    # Сортируем особей по значению функции
    combined.sort(key=rastrigin)

    # Оставляем заданное количество лучших особей
    next_population = combined[:population_size]

    return next_population
