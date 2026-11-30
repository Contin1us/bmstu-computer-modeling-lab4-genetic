
from src.fitness import rastrigin
from src.population import create_population
from src.config import POPULATION_SIZE, GENERATIONS
from src.selection import select_parent
from src.crossover import crossover
from src.mutation import mutate
from src.selection_next import select_next_generation


# Создаём начальную популяцию
population = create_population()

# Запоминаем лучшую особь
best_individual = min(population, key=rastrigin)


# Основной цикл генетического алгоритма
for generation in range(GENERATIONS):

    # Список для новых потомков
    offspring = []

    # Создаём потомков, пока не наберём нужную популяцию
    while len(offspring) < POPULATION_SIZE:

        # Выбираем двух родителей
        parent1 = select_parent(population)
        parent2 = select_parent(population)

        # Выполняем скрещивание
        child1, child2 = crossover(parent1, parent2)

        # Выполняем мутацию
        child1 = mutate(child1)
        child2 = mutate(child2)

        # Добавляем потомков в список
        offspring.extend([child1, child2])

    # Оставляем ровно POPULATION_SIZE потомков
    offspring = offspring[:POPULATION_SIZE]

    # Формируем новое поколение
    population = select_next_generation(
        population,
        offspring,
        POPULATION_SIZE
    )

    # Обновляем лучшее найденное решение
    current_best = min(population, key=rastrigin)

    if rastrigin(current_best) < rastrigin(best_individual):
        best_individual = current_best.copy()


# Выводим итоговые результаты
print("Результаты генетического алгоритма:")
print(f"Количество поколений: {GENERATIONS}")
print(f"Размер популяции: {POPULATION_SIZE}")

print("\nЛучшее найденное решение:")
print(f"x1 = {best_individual[0]}")
print(f"x2 = {best_individual[1]}")
print(f"Значение функции Растригина: {rastrigin(best_individual)}")
