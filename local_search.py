import random
from tsp_common import random_tour, tour_length, two_opt

def local_search(dist, n, max_iterations=1000, seed=42):
    random.seed(seed)
    current_tour = random_tour(n)
    current_length = tour_length(current_tour, dist)
    history = [current_length]
    
    iteration = 0
    improved = True
    
    while improved and iteration < max_iterations:
        improved = False
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                new_tour = two_opt(current_tour, i, j)
                new_length = tour_length(new_tour, dist)
                
                if new_length < current_length:
                    current_tour = new_tour
                    current_length = new_length
                    history.append(current_length)
                    improved = True
                    break  
            if improved:
                break          
        iteration += 1

    return current_tour, current_length, history

if __name__ == "__main__":
    import os
    from tsp_common import load_cities, build_distance_matrix, print_tour, plot_results
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    CSV_PATH = os.path.join(BASE_DIR, "algeria_20_cities_xy.csv")
    
    cities, coords = load_cities(CSV_PATH)
    dist = build_distance_matrix(coords)
    n = len(cities)
    
    print("Running Local Search...")
    tour, length, history = local_search(dist, n, max_iterations=1000)
    
    print_tour(tour, cities, dist)
    plot_results(tour, coords, cities, history, title="Local Search")