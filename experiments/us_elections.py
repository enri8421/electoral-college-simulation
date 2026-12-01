"""Run the historical US example using the original 2004–2020 inputs."""

import random

import pydantic_settings

from electoral_college import data, optimization, plotting, population, simulation
from experiments import config


def run(cfg: config.Config) -> None:
    rng = random.Random(cfg.seed)
    results, seats, states = data.load()
    voters, sizes = population.from_historical_results(results)
    wins = sum(simulation.simulate(voters, seats, [2, 4, 5, 6, 8], rng) for _ in range(cfg.trials))
    print(f"Historical model, before: Republican win rate = {wins / cfg.trials:.3f}")
    redistributed, new_sizes = optimization.find_best_distribution(voters, seats)
    wins = sum(
        simulation.simulate(redistributed, seats, [2, 4, 5, 6, 8], rng) for _ in range(cfg.trials)
    )
    print(f"Historical model, after: Republican win rate = {wins / cfg.trials:.3f}")
    plotting.save_population(voters, cfg.output / "us-before.png", show=cfg.show)
    plotting.save_population(redistributed, cfg.output / "us-after.png", show=cfg.show)
    differences = [
        voters[4][i] / sizes[i] - redistributed[4][i] / new_sizes[i] for i in range(len(states))
    ]
    ordered = [state for _, state in sorted(zip(differences, states, strict=True))]
    print("Largest increases in fifth-group population share:", ", ".join(ordered[:5]))


if __name__ == "__main__":
    run(pydantic_settings.CliApp.run(config.Config))
