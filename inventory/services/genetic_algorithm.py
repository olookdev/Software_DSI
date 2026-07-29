import random


def _total_distance(route, distance_matrix, percetakan_index=0):
    total = distance_matrix[percetakan_index][route[0]]
    for i in range(len(route) - 1):
        total += distance_matrix[route[i]][route[i + 1]]
    return total


def _fitness(route, distance_matrix, percetakan_index=0):
    d = _total_distance(route, distance_matrix, percetakan_index)
    return 1 / (d + 1e-6)


def _create_initial_population(pop_size, cities):
    population = []

    for _ in range(pop_size):
        individual = cities[:]
        random.shuffle(individual)
        population.append(individual)

    return population


def _tournament_selection(population, fitnesses, k=5):
    peserta = random.sample(list(zip(population, fitnesses)), k)
    peserta.sort(key=lambda x: x[1], reverse=True)
    return peserta[0][0]


def _order_crossover(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))
    child = [None] * size
    child[start:end] = parent1[start:end]

    sisa = [gen for gen in parent2 if gen not in child]
    idx = 0

    for i in range(size):
        if child[i] is None:
            child[i] = sisa[idx]
            idx += 1

    return child


def _mutate(individual, mutation_rate=0.02):
    for i in range(len(individual)):
        if random.random() < mutation_rate:
            j = random.randint(0, len(individual) - 1)
            individual[i], individual[j] = individual[j], individual[i]
    return individual


def genetic_algorithm(
    distance_matrix,
    percetakan_index=0,
    pop_size=150,
    generations=500,
    mutation_rate=0.02,
    elite_size=15,
):
    n = len(distance_matrix)
    cities = [i for i in range(n) if i != percetakan_index]

    if len(cities) <= 1:
        return cities, (
            _total_distance(cities, distance_matrix, percetakan_index) if cities else 0
        )

    population = _create_initial_population(pop_size, cities)
    best_route, best_distance = [], float("inf")

    for _ in range(generations):
        fitnesses = [
            _fitness(route, distance_matrix, percetakan_index) for route in population
        ]

        sorted_population = [
            route
            for _, route in sorted(
                zip(fitnesses, population), key=lambda x: x[0], reverse=True
            )
        ]

        new_population = sorted_population[:elite_size]

        while len(new_population) < pop_size:
            parent1 = _tournament_selection(population, fitnesses)
            parent2 = _tournament_selection(population, fitnesses)
            child = _order_crossover(parent1, parent2)
            child = _mutate(child, mutation_rate)
            new_population.append(child)

        population = new_population

        current_best = sorted_population[0]
        current_distance = _total_distance(
            current_best, distance_matrix, percetakan_index
        )
        if current_distance < best_distance:
            best_distance = current_distance
            best_route = current_best

    return best_route, best_distance
