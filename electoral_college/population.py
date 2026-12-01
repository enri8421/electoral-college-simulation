"""Generate synthetic populations or reconstruct the historical example."""

import collections.abc
import random

import numpy as np
import numpy.typing as npt

type Population = list[list[int]]


def sample_uniform(
    n_states: int,
    counts: collections.abc.Sequence[int],
    rng: random.Random,
) -> tuple[Population, list[int]]:
    """Place each voter in a uniformly chosen state."""
    population = [[0] * n_states for _ in counts]
    for group, count in enumerate(counts):
        for _ in range(count):
            population[group][rng.randint(0, n_states - 1)] += 1
    return population, sizes(population)


def sample_gaussian(
    n_states: int,
    counts: collections.abc.Sequence[int],
    rng: random.Random,
) -> tuple[Population, list[int]]:
    """Use the original rounded, clipped Gaussian state assignment."""
    population = [[0] * n_states for _ in counts]
    for group, count in enumerate(counts):
        for _ in range(count):
            state = min(n_states - 1, max(0, round(rng.gauss(n_states // 2, n_states / 6))))
            population[group][state] += 1
    return population, sizes(population)


def sample_biased(
    n_states: int,
    counts: collections.abc.Sequence[int],
    biased_group: int,
    rng: random.Random,
) -> tuple[Population, list[int]]:
    """Give one group a 25% chance of moving into the first half of states."""
    population = [[0] * n_states for _ in counts]
    for group, count in enumerate(counts):
        for _ in range(count):
            state = rng.randint(0, n_states - 1)
            if group == biased_group and rng.random() < 0.25:
                state = rng.randint(0, n_states // 2 - 1)
            population[group][state] += 1
    return population, sizes(population)


def from_historical_results(results: npt.NDArray[np.float64]) -> tuple[Population, list[int]]:
    """Retain the original five-group construction and 1:5000 scaling."""
    population = [[0] * results.shape[1] for _ in range(5)]
    for state in range(results.shape[1]):
        for year in range(results.shape[0]):
            first, second = results[year, state]
            shared = min(first, second)
            population[2][state] += int(shared // 2)
            population[1][state] += int(shared // 4)
            population[3][state] += int(shared // 4)
            group = 4 if first > second else 0
            population[group][state] += int(abs(first - second))
        for group in range(5):
            population[group][state] = round(population[group][state] / 5000)
    return population, sizes(population)


def sizes(population: Population) -> list[int]:
    """Count voters in each state."""
    return [sum(column) for column in zip(*population, strict=True)]
