import random
import math
from tsp_common import random_tour, tour_length, two_opt

def simulated_annealing(dist, n, T_initial=1000.0, cooling_rate=0.995, min_T=0.01, seed=42):
    random.seed(seed)
    current_tour = random_tour(n)
    current_length = tour_length(current_tour, dist)
    
    best_tour = current_tour[:]
    best_length = current_length
    history = [best_length]
    
    T = T_initial
    
    while T > min_T:
        i = random.randint(1, n - 2)
        j = random.randint(i + 1, n - 1)
        
        neighbor_tour = two_opt(current_tour, i, j)
        neighbor_length = tour_length(neighbor_tour, dist)
        
        delta = neighbor_length - current_length
        
        if delta < 0:
            accept = True
        else:
            probability = math.exp(-delta / T)
            accept = random.random() < probability
            
        if accept:
            current_tour = neighbor_tour
            current_length = neighbor_length
            
            if current_length < best_length:
                best_length = current_length
                best_tour = current_tour[:]
                
        history.append(best_length)
        T *= cooling_rate
        
    return best_tour, best_length, history

if __name__ == "__main__":
    import os
    from tsp_common import load_cities, build_distance_matrix, print_tour, plot_results
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    CSV_PATH = os.path.join(BASE_DIR, "algeria_20_cities_xy.csv")
    
    cities, coords = load_cities(CSV_PATH)
    dist = build_distance_matrix(coords)
    n = len(cities)
    
    print("Running Simulated Annealing...")
    tour, length, history = simulated_annealing(dist, n, T_initial=1000.0, cooling_rate=0.995)
    
    print_tour(tour, cities, dist)
    plot_results(tour, coords, cities, history, title="Simulated Annealing")