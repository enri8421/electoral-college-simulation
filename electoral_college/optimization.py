"""The original max-margin population redistribution model."""

import collections.abc
import itertools
import typing

import numpy as np
import pulp

from electoral_college import population


def find_best_distribution(
    voters: population.Population,
    representatives: collections.abc.Sequence[int],
) -> tuple[population.Population, list[int]]:
    """Redistribute the fifth group, retaining the original continuous model."""
    n_states = len(representatives)
    problem = pulp.LpProblem("PopulationRedistribution", pulp.LpMaximize)
    margin = -0.3 * np.array(voters[0]) - 0.1 * np.array(voters[1]) + 0.1 * np.array(voters[3])
    total_moved = sum(voters[4])
    required_votes = sum(representatives) - int(sum(representatives) / 2)
    minimum_states = next(
        count
        for count, votes in enumerate(
            itertools.accumulate(sorted(representatives, reverse=True)),
            1,
        )
        if votes >= required_votes
    )
    # At least minimum_states must share the movable voters. This bound is
    # implied by the model and lets us tighten its original big-M constraints.
    upper_margin = max(0.0, float(margin.max()) + 0.3 * total_moved / minimum_states)
    moved = [
        problem.add_variable(f"population_{i}", lowBound=0, upBound=total_moved)
        for i in range(n_states)
    ]
    excluded = [problem.add_variable(f"excluded_{i}", cat="Binary") for i in range(n_states)]
    minimum_margin = problem.add_variable("minimum_margin", lowBound=0, upBound=upper_margin)
    problem += minimum_margin
    problem += pulp.lpSum(moved) == sum(voters[4])
    problem += pulp.lpSum(excluded[i] * representatives[i] for i in range(n_states)) <= int(
        sum(representatives) / 2,
    )
    for i in range(n_states):
        big_m = min(100_000.0, max(0.0, upper_margin - margin[i]))
        problem += margin[i] + 0.3 * moved[i] + big_m * excluded[i] >= minimum_margin
    solution = problem.solve(pulp.HiGHS(msg=False, gapRel=0, gapAbs=0))
    if solution.status != pulp.LpSolveStatus.Optimal:
        raise RuntimeError(f"Optimization failed: {solution.status.name}")
    result = [group.copy() for group in voters]
    result[4] = [round(typing.cast(float, moved[i].value())) for i in range(n_states)]
    return result, population.sizes(result)
