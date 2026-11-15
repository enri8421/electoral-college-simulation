"""Load the historical input files included with the original paper."""

import pathlib

import numpy as np
import numpy.typing as npt

DIRECTORY = pathlib.Path(__file__).resolve().parents[1] / "data"
YEARS = (2004, 2008, 2012, 2016, 2020)


def load() -> tuple[npt.NDArray[np.float64], list[int], list[str]]:
    """Return election results, electoral votes, and state abbreviations."""
    results = np.stack(
        [np.loadtxt(DIRECTORY / f"presidential-results-{year}.txt") for year in YEARS],
    )
    electors = np.loadtxt(DIRECTORY / "electoral-votes.txt").astype(int).tolist()
    states = np.loadtxt(DIRECTORY / "states.csv", dtype=str).tolist()
    return results, electors, states
