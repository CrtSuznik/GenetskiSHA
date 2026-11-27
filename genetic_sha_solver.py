import json
import os
import random

JSON_PATH = os.path.join(os.path.dirname(__file__), "sha256", "shaKeyValuePairs.json")

POPULATION_SIZE = 100
MAX_GENERATIONS = 200
ELITISM_COUNT = 10
TOURNAMENT_SIZE = 5
MUTATION_RATE = 0.25  # Probability of a digit mutating


def load_sha_tables(json_path: str) -> tuple[dict[str, str], dict[str, int]]:
    """
    Loads the JSON file and returns:
    1. key_to_sha: maps string key ("0".."100000") -> sha256 hex string
    2. sha_to_key: reverse lookup mapping sha256 hex string -> integer key (0..100000)
    """
    with open(json_path, "r", encoding="utf-8") as f:
        key_to_sha = json.load(f)
    sha_to_key = {sha: int(k) for k, sha in key_to_sha.items()}
    return key_to_sha, sha_to_key


def key_to_genes(key: int) -> list[int]:
    """Converts an integer key (0..100000) into a 6-digit gene array, e.g. 4285 -> [0, 0, 4, 2, 8, 5]."""
    return [int(d) for d in f"{key:06d}"]


def genes_to_key(genes: list[int]) -> int:
    """Converts a 6-digit gene array back into a clamped integer key (0..100000)."""
    val = int("".join(str(d) for d in genes))
    return max(0, min(100000, val))


class Entity:
    """
    An entity only holds its SHA-256 value (`self.sha_value`) and its fitness score (`self.error`).
    It does NOT store its integer key as an attribute.
    """

    def __init__(self, sha_value: str, target_sha: str, sha_to_key: dict[str, int]):
        self.sha_value = sha_value
        # Fitness evaluation: compare the underlying keys via the oracle lookup table
        self.error = abs(sha_to_key[target_sha] - sha_to_key[self.sha_value])


def tournament_selection(population: list[Entity]) -> Entity:
    """Picks a random subset of entities and returns the one with the lowest key distance (error)."""
    contenders = random.sample(population, TOURNAMENT_SIZE)
    return min(contenders, key=lambda e: e.error)


def crossover_and_mutate(
    parent1: Entity,
    parent2: Entity,
    target_sha: str,
    key_to_sha: dict[str, str],
    sha_to_key: dict[str, int],
) -> Entity:
    """
    Looks up the parents' keys from their SHA-256 values, performs digit-level crossover
    and mutation on the keys, and spawns a new Entity holding only the resulting SHA-256 value.
    """
    key1 = sha_to_key[parent1.sha_value]
    key2 = sha_to_key[parent2.sha_value]

    genes1 = key_to_genes(key1)
    genes2 = key_to_genes(key2)

    # Crossover: combine digits from both parents' keys
    child_genes = [
        genes1[i] if random.random() < 0.5 else genes2[i]
        for i in range(6)
    ]

    # Mutation: randomly tweak digits
    for i in range(6):
        if random.random() < MUTATION_RATE:
            if i == 0:
                # Most significant digit can only be 0 (or 1 for 100000)
                child_genes[i] = 0 if random.random() < 0.99 else 1
            else:
                # Either nudge the digit by +-1 or pick a random digit 0..9
                if random.random() < 0.5:
                    child_genes[i] = (child_genes[i] + random.choice([-1, 1])) % 10
                else:
                    child_genes[i] = random.randint(0, 9)

    child_key = genes_to_key(child_genes)
    child_sha = key_to_sha[str(child_key)]

    return Entity(child_sha, target_sha, sha_to_key)


def run_simulation():
    print("Loading SHA-256 key-value pairs from JSON...")
    key_to_sha, sha_to_key = load_sha_tables(JSON_PATH)
    all_sha_values = list(sha_to_key.keys())

    # 1. Pick a random SHA-256 value from the JSON as the expected result
    target_sha = random.choice(all_sha_values)
    target_secret_key = sha_to_key[target_sha]

    print(f"\nTarget SHA-256 : {target_sha}")
    print(f"(Hidden Target Key in JSON: {target_secret_key})\n")

    # 2. Spawn 100 entities holding random SHA-256 values from the JSON
    population = [
        Entity(random.choice(all_sha_values), target_sha, sha_to_key)
        for _ in range(POPULATION_SIZE)
    ]
    population.sort(key=lambda e: e.error)

    for gen in range(1, MAX_GENERATIONS + 1):
        best = population[0]
        best_hidden_key = sha_to_key[best.sha_value]

        if gen == 1 or gen % 5 == 0 or best.error == 0:
            print(
                f"Gen {gen:3d} | Best Entity SHA: {best.sha_value[:16]}... "
                f"| Key Distance (Error): {best.error:6d} "
                f"| (Entity's Hidden Key: {best_hidden_key:6d})"
            )

        if best.error == 0:
            print("\n--- Exact Match Found! ---")
            print(f"Generation     : {gen}")
            print(f"Target SHA-256 : {target_sha}")
            print(f"Entity SHA-256 : {best.sha_value}")
            print(f"Revealed Key   : {best_hidden_key}")
            return

        # 3. Evolve next generation (elitism + tournament selection + key crossover & mutation)
        next_generation = population[:ELITISM_COUNT]
        while len(next_generation) < POPULATION_SIZE:
            p1 = tournament_selection(population)
            p2 = tournament_selection(population)
            child = crossover_and_mutate(p1, p2, target_sha, key_to_sha, sha_to_key)
            next_generation.append(child)

        population = sorted(next_generation, key=lambda e: e.error)

    best = population[0]
    print("\n--- Simulation Reached Max Generations ---")
    print(f"Closest Entity SHA: {best.sha_value}")
    print(f"Key Distance      : {best.error} (Revealed Key: {sha_to_key[best.sha_value]})")


if __name__ == "__main__":
    run_simulation()
