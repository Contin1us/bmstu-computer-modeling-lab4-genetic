from src.fitness import rastrigin
from src.population import create_population
from src.config import POPULATION_SIZE, GENERATIONS
from src.selection import select_parent
from src.crossover import crossover
from src.mutation import mutate
from src.selection_next import select_next_generation


def run_genetic_algorithm(generations=None, population_size=None):

    if generations is None:
        generations = GENERATIONS

    if population_size is None:
        population_size = POPULATION_SIZE

    # Создаём начальную популяцию
    population = create_population(population_size)

    # Запоминаем лучшую особь
    best_individual = min(population, key=rastrigin)

    # Создаём список для хранения истории сходимости
    history = [rastrigin(best_individual)]

    # Основной цикл генетического алгоритма
    for generation in range(generations):

        # Создаём список новых потомков
        offspring = []

        # Продолжаем, пока не наберём нужное количество потомков
        while len(offspring) < population_size:

            # Выбираем двух родителей
            parent1 = select_parent(population)
            parent2 = select_parent(population)

            # Выполняем скрещивание
            child1, child2 = crossover(parent1, parent2)

            # Применяем мутацию
            child1 = mutate(child1)
            child2 = mutate(child2)

            # Добавляем потомков в список
            offspring.extend([child1, child2])

        # Оставляем ровно заданное количество потомков
        offspring = offspring[:population_size]

        # Формируем новое поколение
        population = select_next_generation(
            population,
            offspring,
            population_size
        )

        # Находим лучшую особь текущего поколения
        current_best = min(population, key=rastrigin)

        # Обновляем лучшее решение за всё время
        if rastrigin(current_best) < rastrigin(best_individual):
            best_individual = current_best.copy()

        # Сохраняем значение функции
        history.append(rastrigin(best_individual))
    return best_individual, history    


if __name__ == "__main__":

    best_individual, history = run_genetic_algorithm()

    print("Результаты генетического алгоритма:")
    print(f"Количество поколений: {GENERATIONS}")
    print(f"Размер популяции: {POPULATION_SIZE}")

    print("\nЛучшее найденное решение:")
    print(f"x1 = {best_individual[0]}")
    print(f"x2 = {best_individual[1]}")
    print(f"Значение функции Растригина: {rastrigin(best_individual)}")

    print(f"\nКоличество сохранённых значений: {len(history)}")
    print(f"Начальное значение функции: {history[0]}")
    print(f"Итоговое значение функции: {history[-1]}")