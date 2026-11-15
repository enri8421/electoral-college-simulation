"""Small checks for the preserved model and current dependency interfaces."""

import random
import unittest

import numpy as np

from electoral_college import data, optimization, population, simulation
from electoral_college._vendor import apportionment


class ModelTests(unittest.TestCase):
    def test_population_sampling_preserves_voters(self):
        counts = [11, 13, 17, 19, 23]
        samples = [
            population.sample_uniform(5, counts, random.Random(2)),
            population.sample_gaussian(5, counts, random.Random(2)),
            population.sample_biased(5, counts, 4, random.Random(2)),
        ]
        for voters, sizes in samples:
            self.assertEqual([sum(group) for group in voters], counts)
            self.assertEqual(sum(sizes), sum(counts))
            self.assertTrue(all(value >= 0 for group in voters for value in group))

    def test_deterministic_election_limits(self):
        voters = [[3, 5]]
        self.assertEqual(simulation.simulate(voters, [2, 3], [10], random.Random(0)), 1)
        self.assertEqual(simulation.simulate(voters, [2, 3], [0], random.Random(0)), 0)

    def test_historical_inputs(self):
        results, seats, states = data.load()
        self.assertEqual(results.shape, (5, 51, 2))
        self.assertEqual(sum(seats), 538)
        self.assertEqual(len(set(states)), 51)
        voters, sizes = population.from_historical_results(results)
        self.assertEqual(len(voters), 5)
        self.assertEqual(len(sizes), 51)
        self.assertTrue(np.all(results >= 0))

    def test_apportionment(self):
        seats = apportionment.compute("dhondt", [100, 80, 30], 5, verbose=False)
        self.assertEqual(seats, [3, 2, 0])

    def test_solver_preserves_fixed_groups(self):
        voters = [[1, 1, 1], [0, 0, 0], [0, 0, 0], [0, 0, 0], [6, 6, 6]]
        result, sizes = optimization.find_best_distribution(voters, [1, 1, 1])
        self.assertEqual(result[:4], voters[:4])
        self.assertEqual(sum(result[4]), sum(voters[4]))
        self.assertEqual(sorted(result[4]), [0, 9, 9])
        self.assertEqual(sizes, population.sizes(result))
        self.assertTrue(all(value >= 0 for value in result[4]))

    def test_optimization_respects_electoral_weights(self):
        voters = [[1, 1, 1], [0, 0, 0], [0, 0, 0], [0, 0, 0], [6, 6, 6]]
        result, _ = optimization.find_best_distribution(voters, [3, 1, 1])
        self.assertEqual(result[4], [18, 0, 0])

    def test_infeasible_model_is_reported(self):
        voters = [[10, 10, 10], [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]]
        with self.assertRaisesRegex(RuntimeError, "Infeasible"):
            optimization.find_best_distribution(voters, [1, 1, 1])


if __name__ == "__main__":
    unittest.main()
