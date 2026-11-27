import math
import pygad

# Input equation:
# int stRok (a), int moc (b), int iq (c), int sreca (d)
# public double Vrednost(int a, int b, int c, int d)
# {
#     return (double)(d * 3.1 + b * 5.5 + a * b - (Math.Pow(a, c) / (2 * b)));
# }

# Define the search space for each of the 4 genes using PyGAD's gene_space format:
# - stRok (a): 1..10
# - moc   (b): 1..50
# - iq    (c): 1..10
# - sreca (d): 0..50
GENE_SPACE = [
    range(1, 11),  # stRok (a)
    range(1, 51),  # moc   (b)
    range(1, 11),  # iq    (c)
    range(0, 51),  # sreca (d)
]


def fitness_func(ga_instance, solution, solution_idx) -> float:
    """PyGAD always maximizes the fitness value returned by this function."""
    a, b, c, d = int(solution[0]), int(solution[1]), int(solution[2]), int(solution[3])
    if b == 0:
        return -1e18
    return float(d * 3.1 + b * 5.5 + a * b - (math.pow(a, c) / (2 * b)))


def on_generation(ga_instance):
    """Callback triggered after each generation to log progress."""
    gen = ga_instance.generations_completed
    if gen == 1 or gen % 10 == 0 or gen == ga_instance.num_generations:
        solution, fitness, _ = ga_instance.best_solution()
        a, b, c, d = map(int, solution)
        print(
            f"Gen {gen:2d} | Best: Runner(stRok/a={a}, moc/b={b}, iq/c={c}, sreca/d={d}) "
            f"-> Vrednost: {fitness:,.4f}"
        )


def run_with_methods(parent_selection_type: str, crossover_type: str, mutation_type: str):
    print(
        f"\n=== Running PyGAD [Selection: {parent_selection_type}, "
        f"Crossover: {crossover_type}, Mutation: {mutation_type}] ==="
    )

    ga_instance = pygad.GA(
        num_generations=50,
        sol_per_pop=100,                  # 100 runners
        num_parents_mating=40,            # Number of parents selected to mate each gen
        num_genes=4,                      # 4 genes: a (stRok), b (moc), c (iq), d (sreca)
        gene_type=int,                    # Enforce integer genes
        gene_space=GENE_SPACE,            # Allowed range per gene
        fitness_func=fitness_func,
        parent_selection_type=parent_selection_type,  # e.g., "tournament", "sss", "rws", "rank"
        K_tournament=5,                   # Used when parent_selection_type == "tournament"
        keep_elitism=10,                  # Top 10 runners survive unchanged
        crossover_type=crossover_type,    # e.g., "uniform", "single_point", "two_points"
        mutation_type=mutation_type,      # e.g., "random", "swap", "Adaptive"
        mutation_percent_genes=25,        # 25% of genes (1 out of 4) mutate per offspring
        on_generation=on_generation,
    )

    ga_instance.run()

    solution, solution_fitness, _ = ga_instance.best_solution()
    a, b, c, d = map(int, solution)
    print(
        f"Fastest Runner Found: Runner(stRok/a={a}, moc/b={b}, iq/c={c}, sreca/d={d}) "
        f"-> Vrednost: {solution_fitness:,.4f}"
    )


if __name__ == "__main__":
    # Method Set 1: Tournament Selection + Uniform Crossover + Random Mutation (same as our manual script)
    run_with_methods(
        parent_selection_type="tournament",
        crossover_type="uniform",
        mutation_type="random",
    )

    # Method Set 2: Steady-State Selection (sss) + Single-Point Crossover + Random Mutation
    run_with_methods(
        parent_selection_type="sss",
        crossover_type="single_point",
        mutation_type="random",
    )

    # Method Set 3: Rank Selection + Two-Points Crossover + Swap Mutation
    run_with_methods(
        parent_selection_type="rank",
        crossover_type="two_points",
        mutation_type="random",
    )
