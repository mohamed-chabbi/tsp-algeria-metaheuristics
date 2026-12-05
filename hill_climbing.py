import random
from tsp_common import random_tour, tour_length, two_opt

def hill_climbing(dist, n, max_iterations=1000, seed=42):
    random.seed(seed)
    current_tour = random_tour(n)
    current_length = tour_length(current_tour, dist)
    history = [current_length]
    
    iteration = 0
    
    while iteration < max_iterations:
        best_neighbor_tour = None
        best_neighbor_length = current_length
        
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                neighbor_tour = two_opt(current_tour, i, j)
                neighbor_length = tour_length(neighbor_tour, dist)
                
                if neighbor_length < best_neighbor_length:
                    best_neighbor_length = neighbor_length
                    best_neighbor_tour = neighbor_tour
                    
        if best_neighbor_tour is not None:
            current_tour = best_neighbor_tour
            current_length = best_neighbor_length
            history.append(current_length)
            iteration += 1
        else:
            break
            
    return current_tour, current_length, history

if __name__ == "__main__":
    import os
    from tsp_common import load_cities, build_distance_matrix, print_tour, plot_results
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    CSV_PATH = os.path.join(BASE_DIR, "algeria_20_cities_xy.csv")
    
    cities, coords = load_cities(CSV_PATH)
    dist = build_distance_matrix(coords)
    n = len(cities)
    
    print("Running Hill Climbing...")
    tour, length, history = hill_climbing(dist, n, max_iterations=1000)
    
    print_tour(tour, cities, dist)
    plot_results(tour, coords, cities, history, title="Hill Climbing")