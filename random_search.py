import random
from tsp_common import random_tour, tour_length

def random_search(dist, n, iterations=20000, seed=42):
    random.seed(seed)
    best_tour = None
    best_length = float("inf")
    history = []
    
    for _ in range(iterations):
        tour = random_tour(n)
        length = tour_length(tour, dist)
        if length < best_length:
            best_length = length
            best_tour = tour
        history.append(best_length)
        
    return best_tour, best_length, history

if __name__ == "__main__":
    import os
    from tsp_common import load_cities, build_distance_matrix, print_tour, plot_results
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    CSV_PATH = os.path.join(BASE_DIR, "algeria_20_cities_xy.csv")
    
    cities, coords = load_cities(CSV_PATH)
    dist = build_distance_matrix(coords)
    n = len(cities)
    
    print("Running Random Search...")
    tour, length, history = random_search(dist, n, iterations=20000)
    
    print_tour(tour, cities, dist)
    plot_results(tour, coords, cities, history, title="Random Search")