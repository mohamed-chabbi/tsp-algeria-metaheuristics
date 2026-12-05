import random
from tsp_common import random_tour, tour_length

def order_crossover(parent1, parent2):
    n = len(parent1)
    child = [parent1[0]] + [-1] * (n - 1)
    
    start, end = sorted(random.sample(range(1, n), 2))
    child[start:end+1] = parent1[start:end+1]
    
    p2_idx = 1
    for i in range(1, n):
        if child[i] == -1:
            while parent2[p2_idx] in child:
                p2_idx += 1
            child[i] = parent2[p2_idx]
            
    return child

def swap_mutation(tour, mutation_rate):
    if random.random() < mutation_rate:
        i, j = random.sample(range(1, len(tour)), 2)
        tour[i], tour[j] = tour[j], tour[i]
    return tour

def genetic_algorithm(dist, n, pop_size=100, generations=300, mutation_rate=0.2, seed=42):
    random.seed(seed)
    population = [random_tour(n) for _ in range(pop_size)]
    history = []
    
    for gen in range(generations):
        population.sort(key=lambda tour: tour_length(tour, dist))
        best_tour = population[0]
        best_length = tour_length(best_tour, dist)
        history.append(best_length)
        
        new_population = [best_tour[:]] 
        
        while len(new_population) < pop_size:
            p1 = min(random.sample(population, 3), key=lambda t: tour_length(t, dist))
            p2 = min(random.sample(population, 3), key=lambda t: tour_length(t, dist))
            
            child = order_crossover(p1, p2)
            child = swap_mutation(child, mutation_rate)
            
            new_population.append(child)
            
        population = new_population

    population.sort(key=lambda tour: tour_length(tour, dist))
    best_tour = population[0]
    best_length = tour_length(best_tour, dist)
    
    return best_tour, best_length, history

if __name__ == "__main__":
    import os
    from tsp_common import load_cities, build_distance_matrix, print_tour, plot_results
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    CSV_PATH = os.path.join(BASE_DIR, "algeria_20_cities_xy.csv")
    
    cities, coords = load_cities(CSV_PATH)
    dist = build_distance_matrix(coords)
    n = len(cities)
    
    print("Running Genetic Algorithm...")
    tour, length, history = genetic_algorithm(dist, n, pop_size=100, generations=300)
    
    print_tour(tour, cities, dist)
    plot_results(tour, coords, cities, history, title="Genetic Algorithm")