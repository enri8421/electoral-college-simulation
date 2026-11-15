"""Simulate the original two-stage election with voter-by-voter sampling."""

import collections.abc
import random

from electoral_college import population


def simulate(
    voters: population.Population,
    representatives: collections.abc.Sequence[int],
    probabilities: collections.abc.Sequence[int],
    rng: random.Random,
) -> int:
    """Return 1 for a win; probabilities are integer tenths, as in the paper."""
    electoral_votes = 0.0
    sizes = population.sizes(voters)
    for state, seats in enumerate(representatives):
        votes = 0
        for group, probability in enumerate(probabilities):
            for _ in range(voters[group][state]):
                if rng.randint(1, 10) <= probability:
                    votes += 1
        if votes == sizes[state] / 2:
            electoral_votes += seats / 2
        elif votes > sizes[state] / 2:
            electoral_votes += seats
    return int(round(electoral_votes / sum(representatives)))
