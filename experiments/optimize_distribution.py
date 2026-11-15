"""Compare the original synthetic populations before and after redistribution."""

import random

import pydantic_settings

from electoral_college import optimization, plotting, population, simulation
from electoral_college._vendor import apportionment
from experiments import config


def run(cfg: config.Config) -> None:
    rng = random.Random(cfg.seed)
    for name, fifth_group in [("balanced", 10_001), ("minority", 7501)]:
        voters, sizes = population.sample_biased(50, [10_001] * 4 + [fifth_group], 0, rng)
        seats = apportionment.compute("dhondt", sizes, 401, verbose=False)
        wins = sum(
            simulation.simulate(voters, seats, [8, 6, 5, 4, 2], rng) for _ in range(cfg.trials)
        )
        print(f"{name}, before: fifth-group candidate win rate = {1 - wins / cfg.trials:.3f}")
        redistributed, new_sizes = optimization.find_best_distribution(voters, seats)
        new_seats = apportionment.compute("dhondt", new_sizes, 401, verbose=False)
        wins = sum(
            simulation.simulate(redistributed, new_seats, [8, 6, 5, 4, 2], rng)
            for _ in range(cfg.trials)
        )
        print(f"{name}, after: fifth-group candidate win rate = {1 - wins / cfg.trials:.3f}")
        plotting.save_population(voters, cfg.output / f"synthetic-{name}-before.png", show=cfg.show)
        plotting.save_population(
            redistributed,
            cfg.output / f"synthetic-{name}-after.png",
            show=cfg.show,
        )


if __name__ == "__main__":
    run(pydantic_settings.CliApp.run(config.Config))
