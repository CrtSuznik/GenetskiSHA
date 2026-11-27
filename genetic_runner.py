import random
import math

# Input equation:
# int stRok (a), int moc (b), int iq (c), int sreca (d)
# public double Vrednost(int a, int b, int c, int d)
# {
#     return (double)(d * 3.1 + b * 5.5 + a * b - (Math.Pow(a, c) / (2 * b)));
# }

# Define realistic bounds for each gene (integer parameter) so the minimum is bounded.
# Note: b (moc) cannot be 0 because of division by (2 * b).
GENE_BOUNDS = {
    "stRok": (1, 10),   # a: number of arms/hands
    "moc":   (1, 50),   # b: strength/power (must be >= 1 to avoid division by zero)
    "iq":    (1, 10),   # c: intelligence (used as exponent in a^c)
    "sreca": (0, 50),   # d: luck
}

POPULATION_SIZE = 100
GENERATIONS = 50
ELITISM_COUNT = 2       # Top runners kept unchanged each generation
TOURNAMENT_SIZE = 5      # Runners competing in tournament selection
MUTATION_RATE = 0.2      # Probability of a gene mutating


class Runner:
    def __init__(self, a=None, b=None, c=None, d=None):
        self.a = a if a is not None else random.randint(*GENE_BOUNDS["stRok"])
        self.b = b if b is not None else random.randint(*GENE_BOUNDS["moc"])
        self.c = c if c is not None else random.randint(*GENE_BOUNDS["iq"])
        self.d = d if d is not None else random.randint(*GENE_BOUNDS["sreca"])
        self.score = self.vrednost()

    def vrednost(self) -> float:
        """Evaluates the equation (higher is faster/better)."""
        if self.b == 0:
            return float("-inf")
        return float(
            self.d * 3.1
            + self.b * 5.5
            + self.a * self.b
            - (math.pow(self.a, self.c) / (2 * self.b))
        )

    def __repr__(self) -> str:
        return (
            f"Runner(stRok/a={self.a}, moc/b={self.b}, iq/c={self.c}, sreca/d={self.d}) "
            f"-> Vrednost: {self.score:,.4f}"
        )


def tournament_selection(population: list[Runner]) -> Runner:
    """Picks a random subset of runners and returns the one with the highest score."""
    contenders = random.sample(population, TOURNAMENT_SIZE)
    return max(contenders, key=lambda r: r.score)


def crossover(parent1: Runner, parent2: Runner) -> Runner:
    """Combines genes (a, b, c, d) from two parents randomly."""
    a = parent1.a if random.random() < 0.5 else parent2.a
    b = parent1.b if random.random() < 0.5 else parent2.b
    c = parent1.c if random.random() < 0.5 else parent2.c
    d = parent1.d if random.random() < 0.5 else parent2.d
    return Runner(a, b, c, d)


def mutate(runner: Runner) -> Runner:
    """Randomly alters a runner's genes within the allowed bounds."""
    a, b, c, d = runner.a, runner.b, runner.c, runner.d

    if random.random() < MUTATION_RATE:
        a = random.randint(*GENE_BOUNDS["stRok"])
    if random.random() < MUTATION_RATE:
        b = random.randint(*GENE_BOUNDS["moc"])
    if random.random() < MUTATION_RATE:
        c = random.randint(*GENE_BOUNDS["iq"])
    if random.random() < MUTATION_RATE:
        d = random.randint(*GENE_BOUNDS["sreca"])

    return Runner(a, b, c, d)


def run_simulation():
    # 1. Spawn initial population of 100 runners
    population = [Runner() for _ in range(POPULATION_SIZE)]
    population.sort(key=lambda r: r.score, reverse=True)

    print(f"--- Starting Genetic Algorithm ({POPULATION_SIZE} runners, {GENERATIONS} generations) ---")
    print(f"Gene bounds: {GENE_BOUNDS}\n")
    print(f"Gen  0 | Best: {population[0]}")

    # 2. Evolve across generations
    for gen in range(1, GENERATIONS + 1):
        # Elitism: preserve the top performers automatically
        next_generation = population[:ELITISM_COUNT]

        # Fill the rest of the 100 slots with crossover + mutation offspring
        while len(next_generation) < POPULATION_SIZE:
            p1 = tournament_selection(population)
            p2 = tournament_selection(population)
            child = crossover(p1, p2)
            child = mutate(child)
            next_generation.append(child)

        population = sorted(next_generation, key=lambda r: r.score, reverse=True)

        if gen % 5 == 0 or gen == 1 or gen == GENERATIONS:
            print(f"Gen {gen:2d} | Best: {population[0]}")

    best = population[0]
    print("\n--- Simulation Complete ---")
    print(f"Fastest Runner Found: {best}")


if __name__ == "__main__":
    run_simulation()
