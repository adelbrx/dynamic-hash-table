import random
from hashtable import HashTable
import matplotlib.pyplot as plt

from time import perf_counter


def run_experiment(
    n_insertions=100_000,
    initial_capacity=16,
    load_factor_threshold=0.75
):
    ht = HashTable(initial_capacity=initial_capacity,
                   load_factor_threshold=load_factor_threshold)

    costs = []
    keys_used = set()

    start_time = perf_counter()

    for i in range(n_insertions):
        key = random.randint(0, n_insertions * 10)
        while key in keys_used:
            key = random.randint(0, n_insertions * 10)
        keys_used.add(key)

        value = i
        cost = ht.insert(key, value)
        costs.append(cost)

    end_time = perf_counter()

    avg_cost = sum(costs) / len(costs)
    print(f"Nombre d'insertions : {n_insertions}")
    print(f"Coût moyen par insertion : {avg_cost:.3f} opérations")
    print(f"Temps réel total : {end_time - start_time:.3f} s")

    # Graphique brut coût par insertion
    x = list(range(1, n_insertions + 1))
    plt.figure()
    plt.scatter(x, costs, s=1)
    plt.xlabel("Numéro de l'insertion")
    plt.ylabel("Coût de l'insertion")
    plt.title("Coût de chaque insertion dans la HashTable dynamique")
    plt.grid(True)
    plt.show()

    return costs


if __name__ == "__main__":
    run_experiment(
        n_insertions=50_000,
        initial_capacity=16,
        load_factor_threshold=0.75
    )
