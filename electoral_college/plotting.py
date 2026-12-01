"""Simple stacked population plots for the two optimization experiments."""

import pathlib

import matplotlib.pyplot as plt
import numpy as np

from electoral_college import population


def save_population(
    voters: population.Population,
    path: pathlib.Path,
    *,
    show: bool = False,
) -> None:
    """Save the five voter groups in their original blue-to-red order."""
    fig, ax = plt.subplots(figsize=(9, 4))
    bottom = np.zeros(len(voters[0]))
    colors = ["blue", "lightskyblue", "grey", "lightcoral", "red"]
    for group, color in zip(voters, colors, strict=True):
        ax.bar(range(len(group)), group, bottom=bottom, color=color)
        bottom += group
    ax.set(xlabel="State index", ylabel="Simulated voters")
    fig.tight_layout()
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)
    if show:
        plt.show()
    plt.close(fig)
