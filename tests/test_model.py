"""Small checks for the preserved model and current dependency interfaces."""

import random

import numpy as np
import pytest

from electoral_college import data, optimization, population, simulation
from electoral_college._vendor import apportionment


def test_population_sampling_preserves_voters():
    counts = [11, 13, 17, 19, 23]
    samples = [
        population.sample_uniform(5, counts, random.Random(2)),
        population.sample_gaussian(5, counts, random.Random(2)),
        population.sample_biased(5, counts, 4, random.Random(2)),
    ]
    for voters, sizes in samples:
        assert [sum(group) for group in voters] == counts
        assert sum(sizes) == sum(counts)
        assert all(value >= 0 for group in voters for value in group)


def test_deterministic_election_limits():
    voters = [[3, 5]]
    assert simulation.simulate(voters, [2, 3], [10], random.Random(0)) == 1
    assert simulation.simulate(voters, [2, 3], [0], random.Random(0)) == 0


def test_historical_inputs():
    results, seats, states = data.load()
    assert results.shape == (5, 51, 2)
    assert sum(seats) == 538
    assert len(set(states)) == 51
    voters, sizes = population.from_historical_results(results)
    assert len(voters) == 5
    assert len(sizes) == 51
    assert np.all(results >= 0)


def test_apportionment():
    seats = apportionment.compute("dhondt", [100, 80, 30], 5, verbose=False)
    assert seats == [3, 2, 0]


def test_solver_preserves_fixed_groups():
    voters = [[1, 1, 1], [0, 0, 0], [0, 0, 0], [0, 0, 0], [6, 6, 6]]
    result, sizes = optimization.find_best_distribution(voters, [1, 1, 1])
    assert result[:4] == voters[:4]
    assert sum(result[4]) == sum(voters[4])
    assert sorted(result[4]) == [0, 9, 9]
    assert sizes == population.sizes(result)
    assert all(value >= 0 for value in result[4])


def test_optimization_respects_electoral_weights():
    voters = [[1, 1, 1], [0, 0, 0], [0, 0, 0], [0, 0, 0], [6, 6, 6]]
    result, _ = optimization.find_best_distribution(voters, [3, 1, 1])
    assert result[4] == [18, 0, 0]


def test_infeasible_model_is_reported():
    voters = [[10, 10, 10], [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]]
    with pytest.raises(RuntimeError, match="Infeasible"):
        optimization.find_best_distribution(voters, [1, 1, 1])
