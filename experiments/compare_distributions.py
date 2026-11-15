"""Compare uniform, Gaussian, and biased population distributions."""

import functools
import random

import pydantic
import pydantic_settings
import scipy.stats

from electoral_college import population, simulation
from electoral_college._vendor import apportionment
from experiments import config


class Config(config.Config):
    trials: pydantic.PositiveInt = 10_000


def run(cfg: Config) -> dict[str, float]:
    rng = random.Random(cfg.seed)
    counts = [10_001] * 5
    samplers = {
        "uniform": functools.partial(population.sample_uniform, 50, counts, rng),
        "gaussian": functools.partial(population.sample_gaussian, 50, counts, rng),
        "biased": functools.partial(population.sample_biased, 50, counts, 4, rng),
    }
    results = {}
    for name, sample in samplers.items():
        wins = 0
        for _ in range(cfg.trials):
            voters, sizes = sample()
            seats = apportionment.compute("dhondt", sizes, 401, verbose=False)
            wins += simulation.simulate(voters, seats, [8, 6, 5, 4, 2], rng)
        pvalue = float(scipy.stats.binomtest(wins, cfg.trials, p=0.5).pvalue)
        results[name] = pvalue
        print(f"{name}: {wins}/{cfg.trials} wins; binomial p-value = {pvalue:.6g}")
    return results


if __name__ == "__main__":
    run(pydantic_settings.CliApp.run(Config))
