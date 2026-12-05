import random
from tsp_common import random_tour, tour_length, two_opt

def tabu_search(dist, n, max_iterations=1000, tabu_tenure=10, seed=42):
    random.seed(seed)
    current_tour = random_tour(n)
    current_length = tour_length(current_tour, dist)
    
    best_tour = current_tour[:]
    best_length = current_length
    history = [best_length]
    
    tabu_list = {}
    
    for iteration in range(max_iterations):
        best_neighbor_tour = None
        best_neighbor_length = float("inf")
        best_move = None
        
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                neighbor_tour = two_opt(current_tour, i, j)
                neighbor_length = tour_length(neighbor_tour, dist)
                
                is_tabu = False
                if (i, j) in tabu_list:
                    if iteration < tabu_list[(i, j)]:
                        is_tabu = True
                
                if is_tabu and neighbor_length < best_length:
                    is_tabu = False
                
                if not is_tabu and neighbor_length < best_neighbor_length:
                    best_neighbor_length = neighbor_length
                    best_neighbor_tour = neighbor_tour
                    best_move = (i, j)
                    
        if best_neighbor_tour is not None:
            current_tour = best_neighbor_tour
            current_length = best_neighbor_length
            
            tabu_list[best_move] = iteration + tabu_tenure
            tabu_list[(best_move[1], best_move[0])] = iteration + tabu_tenure
            
            if current_length < best_length:
                best_length = current_length
                best_tour = current_tour[:]
                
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
    
    print("Running Tabu Search...")
    tour, length, history = tabu_search(dist, n, max_iterations=1000, tabu_tenure=10)
    
    print_tour(tour, cities, dist)
    plot_results(tour, coords, cities, history, title="Tabu Search")