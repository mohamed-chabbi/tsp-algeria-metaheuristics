# TSP Algeria - Metaheuristics Optimization

This project solves the **Traveling Salesman Problem (TSP)** for 20 major Algerian cities. Starting from Algiers, the goal is to find the shortest possible cyclic route that visits every city exactly once and returns to Algiers. 

## 📂 Project Structure

The project is designed so that **each algorithm is standalone** and can be executed independently. There is no main runner; you simply execute the file of the algorithm you want to test.

*   `algeria_20_cities_xy.csv`: The dataset containing the coordinates (x, y) of the 20 cities.
*   `tsp_common.py`: Shared utility functions (loading data, building distance matrix, 2-opt swap, and plotting side-by-side graphs).
*   `random_search.py`: Baseline random search.
*   `local_search.py`: First-improvement local search.
*   `hill_climbing.py`: Best-improvement hill climbing.
*   `simulated_annealing.py`: Simulated annealing (Boltzmann acceptance).
*   `tabu_search.py`: Tabu search with memory (tabu list).
*   `genetic_algorithm.py`: Genetic algorithm (Order Crossover + Swap Mutation).

## 🛠️ Prerequisites

Make sure you have Python 3 installed, along with the `matplotlib` library for visualization:
