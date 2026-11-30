import matplotlib.pyplot as plt
import numpy as np
import time

from src.config import POPULATION_SIZE, GENERATIONS, RUNS
from main import run_genetic_algorithm
from src.fitness import rastrigin


# Запускаем генетический алгоритм
best_individual, history = run_genetic_algorithm()
# Собираем истории сходимости 30 независимых запусков
histories = []

for run in range(RUNS):
    best_individual, history = run_genetic_algorithm(
        generations=GENERATIONS,
        population_size=POPULATION_SIZE
    )

    histories.append(history)

# Рассчитываем среднее значение функции для каждого поколения
mean_history = np.mean(histories, axis=0)

# Строим усреднённый график сходимости
plt.figure(figsize=(10, 6))

plt.plot(
    range(len(mean_history)),
    mean_history,
    linewidth=2,
    marker="o",
    markersize=3,
    markevery=10
)

plt.title("Средняя сходимость генетического алгоритма")
plt.xlabel("Поколение")
plt.ylabel("Среднее лучшее значение функции Растригина")

plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig("results/convergence.png", dpi=300)
plt.show()



# Исследуем влияние размера популяции


# Исследуем влияние размера популяции

population_values = [20, 50, 100, 150]

mean_results = []
time_results = []

for population_size in population_values:

    results = []
    run_times = []

    # Выполняем 30 независимых запусков
    for run in range(RUNS):

        # Засекаем время перед запуском
        start_time = time.perf_counter()

        best_individual, history = run_genetic_algorithm(
            generations=200,
            population_size=population_size
        )

        # Засекаем время после запуска
        end_time = time.perf_counter()

        # Вычисляем продолжительность выполнения
        elapsed_time = end_time - start_time

        results.append(rastrigin(best_individual))
        run_times.append(elapsed_time)

    # Рассчитываем среднее качество решения
    mean_value = np.mean(results)
    mean_results.append(mean_value)

    # Рассчитываем среднее время выполнения
    mean_time = np.mean(run_times)
    time_results.append(mean_time)

    print(f"\nРазмер популяции: {population_size}")
    print(f"Среднее значение функции: {mean_value:.6f}")
    print(f"Среднее время выполнения: {mean_time:.6f} сек.")

# Строим график влияния размера популяции
plt.figure(figsize=(9, 5))

plt.plot(
    population_values,
    mean_results,
    marker="o"
)

plt.title("Влияние размера популяции на качество решения")
plt.xlabel("Размер популяции")
plt.ylabel("Среднее значение функции Растригина")
plt.grid(True)

plt.savefig("results/population_effect.png", dpi=300)
plt.show()


# Строим график зависимости времени от размера популяции
plt.figure(figsize=(10, 6))

plt.plot(
    population_values,
    time_results,
    marker="o",
    linewidth=2,
    markersize=7
)

plt.title("Зависимость времени выполнения от размера популяции")
plt.xlabel("Размер популяции")
plt.ylabel("Среднее время выполнения (сек.)")

plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig("results/execution_time.png", dpi=300)
plt.show()


# Исследуем влияние количества поколений

generation_values = [20, 50, 100, 200, 500]

generation_results = []

for generation_count in generation_values:

    results = []

    # Выполняем независимые запуски
    for run in range(RUNS):

        best_individual, history = run_genetic_algorithm(
            generations=generation_count,
            population_size=POPULATION_SIZE
        )

        results.append(rastrigin(best_individual))

    # Рассчитываем среднее качество решения
    mean_value = np.mean(results)
    generation_results.append(mean_value)

    print(f"\nКоличество поколений: {generation_count}")
    print(f"Среднее значение функции: {mean_value:.6f}")


# Строим график влияния количества поколений

plt.figure(figsize=(10, 6))

plt.plot(
    generation_values,
    generation_results,
    marker="o",
    linewidth=2,
    markersize=7
)

plt.title("Влияние количества поколений на качество решения")
plt.xlabel("Количество поколений")
plt.ylabel("Среднее значение функции Растригина")

plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig("results/generations_effect.png", dpi=300)
plt.show()
