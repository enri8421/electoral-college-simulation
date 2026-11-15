<div align="center">
  <h1>Electoral College Simulation</h1>
  <p>Population distribution, indirect elections, and mixed-integer optimization.</p>
</div>

A small research project by **Enrico Bianchi**, accompanying the January 2021
paper [A closer look to the United States presidential election](docs/electoral-college-paper.pdf).
A [revised, editable edition](docs/electoral-college-paper-revised.pdf) now clarifies
the mathematics, improves the English, and links the sources.
See the [paper source and build instructions](paper/README.md).
It explores how the geographic distribution of voters affects outcomes in a
two-stage election, using stochastic simulation and a population redistribution
model written with PuLP and solved with HiGHS.

The code contains three experiments:

| Experiment | Purpose |
| :-- | :-- |
| Population distributions | Compare uniform, Gaussian, and biased assignments in a synthetic nation. |
| Synthetic optimization | Redistribute one voter group, then compare simulated outcomes before and after. |
| Historical US example | Construct the original five-group model from the included 2004–2020 election data. |

## Run

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then:

```sh
uv sync --locked
uv run python -m experiments.compare_distributions --trials 10
uv run python -m experiments.optimize_distribution --trials 10
uv run python -m experiments.us_elections --trials 10
```

The commands above use small trial counts to check the pipeline. Original defaults
are 10,000 trials for the distribution comparison and 1,000 for the optimization
experiments. Run a command without `--trials` to use its original budget; the
voter-by-voter simulations can take a while.

Every experiment defaults to seed **2**. Use `--seed`, `--output`, or `--help` for
settings. Optimization experiments save plots to `results/`; add `--show` to open
plot windows. HiGHS is installed through PuLP's solver extra, so no separate solver
installation is needed.

## Historical figures

These plots are preserved from the 2021 project, rather than regenerated claims
under the current dependencies.

| Synthetic population | Historical US model |
| :--: | :--: |
| ![Synthetic population before redistribution](results/historical/synthetic-before.png) | ![US model before redistribution](results/historical/us-before.png) |
| ![Synthetic population after redistribution](results/historical/synthetic-after.png) | ![US model after redistribution](results/historical/us-after.png) |

## Model and scope

Voters belong to five groups with different probabilities of supporting a
candidate. Each state awards all its representatives to its local winner, with
half awarded to each candidate in a local tie. Synthetic experiments use
D'Hondt/Jefferson apportionment; the historical example retains the original
Electoral College allocation. National ties retain the original rounding rule.

The optimizer redistributes only the fifth voter group and maximizes a margin
surrogate, subject to an electoral-vote constraint. Bounds already implied by
the model tighten the solver formulation without changing its feasible solutions. It retains the original
continuous population variables and rounds the solution to whole voters, which
can slightly change the group's total. It does not directly optimize the Monte
Carlo win probability. The synthetic experiment recalculates apportionment after
redistribution; the historical example keeps electoral votes fixed.

This is a simplified historical model, not an election forecast. It omits
third-party candidates and district-level exceptions. The bundled inputs and
paper are preserved; current dependencies and solver versions may give different
optimal allocations and numerical results.

## Layout

```text
electoral_college/      # population sampling, election simulation, optimization, plots
  _vendor/             # original apportionment implementation, with attribution
experiments/           # three small command-line entry points
data/                  # historical inputs and provenance
paper/                 # Quarto source, bibliography, styling, and archived Overleaf source
docs/                  # original paper and rebuilt PDF/HTML edition
results/historical/    # original figures
tests/                 # model and solver regression checks
licenses/              # bundled third-party license
```

## Rebuild the paper

```sh
uv run python paper/build.py
```

This renders the editable Quarto source with Typst and updates the PDF and HTML
under `docs/`. It recalculates the documented statistical check, without rerunning
the simulations. See [paper setup](paper/README.md) and the
[revision notes](paper/revision-notes.md) for verified corrections and limitations.

## Development

```sh
uv run ruff check --extend-select COM812 .
uv run ruff format --check .
uv run pyright
uv run python -W error::FutureWarning -m unittest discover -s tests -v
```

Python 3.12, dependency versions, formatting, type checks, and CI are configured
in `.python-version`, `pyproject.toml`, and `uv.lock`. The bundled third-party code
is kept unchanged and excluded from formatting and type cleanup.

## License and attribution

Project code: [MIT License](LICENSE), Enrico Bianchi. The apportionment routines
come from [Martin Lackner's apportionment library](https://github.com/martinlackner/apportionment)
and retain their [MIT license](licenses/apportionment-MIT.txt). See [NOTICE](NOTICE)
and [data provenance](data/README.md) for the retained third-party material.

The repository was originally named `MLP`; GitHub redirects its old URL to this one.
