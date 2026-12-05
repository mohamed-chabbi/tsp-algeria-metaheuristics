import csv
import math
import random
import matplotlib.pyplot as plt

ALGIERS_INDEX = 0


def load_cities(filepath):
    cities = []
    coords = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cities.append(row["city"])
            coords.append((float(row["x_km"]), float(row["y_km"])))
    return cities, coords


def build_distance_matrix(coords):
    n = len(coords)
    dist = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = coords[i][0] - coords[j][0]
            dy = coords[i][1] - coords[j][1]
            d = math.hypot(dx, dy)
            dist[i][j] = d
            dist[j][i] = d
    return dist


def tour_length(tour, dist):
    n = len(tour)
    total = 0.0
    for i in range(n):
        total += dist[tour[i]][tour[(i + 1) % n]]
    return total


def random_tour(n, start=ALGIERS_INDEX, rng=None):
    rng = rng or random
    rest = [i for i in range(n) if i != start]
    rng.shuffle(rest)
    return [start] + rest


def two_opt(tour, i, j):
    new_tour = tour[:]
    new_tour[i:j + 1] = reversed(new_tour[i:j + 1])
    return new_tour


def print_tour(tour, cities, dist):
    names = [cities[i] for i in tour]
    names.append(cities[tour[0]])
    print(" -> ".join(names))
    print("Total distance: {:.2f} km".format(tour_length(tour, dist)))


def plot_results(tour, coords, cities, history, title="Results"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    n = len(tour)
    xs = [coords[tour[i]][0] for i in range(n)] + [coords[tour[0]][0]]
    ys = [coords[tour[i]][1] for i in range(n)] + [coords[tour[0]][1]]
    ax1.plot(xs, ys, "b-", linewidth=1.4)
    ax1.scatter(xs, ys, c="red", zorder=5)
    
    for i, idx in enumerate(tour):
        ax1.annotate(cities[idx], (coords[idx][0], coords[idx][1]),
                     fontsize=7, xytext=(3, 3), textcoords="offset points")
    ax1.set_title(f"{title} - Tour")
    ax1.set_xlabel("x (km)")
    ax1.set_ylabel("y (km)")
    ax1.grid(True, alpha=0.3)
    
    ax2.plot(history, color="green")
    ax2.set_title(f"{title} - Convergence")
    ax2.set_xlabel("Iteration / Generation")
    ax2.set_ylabel("Best tour length (km)")
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()