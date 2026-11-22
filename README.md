<div align="center">
  <h1>Electoral College Simulation</h1>
  <p>Population distribution, indirect elections, and mixed-integer optimization.</p>
  <p><strong><a href="paper.pdf">Read the paper (PDF)</a></strong> · <a href="paper/paper.qmd">Editable source</a> · <a href="paper/README.md">Build instructions</a></p>
</div>

A small research project by **Enrico Bianchi**. It explores how the geographic distribution of voters affects outcomes in
a two-stage election, using stochastic simulation and a population redistribution
model written with PuLP and solved with HiGHS.

The paper explains the model, its assumptions, and the reported simulation results.

The code contains three experiments:

| Experiment | Purpose |
| :-- | :-- |
| Population distributions | Compare uniform, Gaussian, and biased assignments in a synthetic nation. |
| Synthetic optimization | Redistribute one voter group, then compare simulated outcomes before and after. |
| Historical US example | Construct a five-group model from the included 2004–2020 election data. |

## Run

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then:

```sh
uv sync --locked
uv run python -m experiments.compare_distributions --trials 10
uv run python -m experiments.optimize_distribution --trials 10
uv run python -m experiments.us_elections --trials 10
```

The commands above use small trial counts to check the pipeline. Default budgets
are 10,000 trials for the distribution comparison and 1,000 for the optimization
experiments. Run a command without `--trials` to use its default budget; the
voter-by-voter simulations can take a while.

Every experiment defaults to seed **2**. Use `--seed`, `--output`, or `--help` for
settings. Optimization experiments save plots to `results/`; add `--show` to open
plot windows. HiGHS is installed through PuLP's solver extra, so no separate solver
installation is needed.

## Paper

- [Read the paper (PDF)](paper.pdf).
- [Download the HTML edition](https://github.com/enri8421/electoral-college-simulation/raw/refs/heads/main/paper.html).
- [Edit the Quarto source](paper/paper.qmd) or [rebuild both formats](paper/README.md).

The PDF and self-contained HTML are committed at the repository root. Source,
figures, bibliography, and build instructions live in `paper/`. Experiment plots
are written to ignored `results/`.

## Model and scope

Voters belong to five groups with different probabilities of supporting a
candidate. Each state awards all its representatives to its local winner, with
half awarded to each candidate in a local tie. Synthetic experiments use
D'Hondt/Jefferson apportionment; the historical example uses the bundled
Electoral College allocation. National ties follow the documented rounding rule.

The optimizer redistributes only the fifth voter group and maximizes a margin
surrogate, subject to an electoral-vote constraint. Bounds already implied by
the model tighten the solver formulation without changing its feasible solutions.
It uses continuous population variables and rounds the solution to whole voters, which
can slightly change the group's total. It does not directly optimize the Monte
Carlo win probability. The synthetic experiment recalculates apportionment after
redistribution; the historical example keeps electoral votes fixed.

This is a simplified historical model, not an election forecast. It omits
third-party candidates and district-level exceptions. The paper distinguishes reported summaries from recalculated statistics;
solver and dependency versions can affect optimal allocations and numerical results.

## Layout

```text
electoral_college/      # population sampling, election simulation, optimization, plots
  _vendor/             # original apportionment implementation, with attribution
experiments/           # three small command-line entry points
data/                  # historical inputs and provenance
paper/                 # Quarto source, figures, bibliography, and styling
paper.pdf / paper.html # compiled paper
results/               # generated experiment plots (ignored)
tests/                 # model and solver regression checks
licenses/              # bundled third-party license
```

## Rebuild the paper

```sh
uv run python paper/build.py
```

This renders the editable Quarto source with Typst and updates the PDF and HTML
at the repository root. It recalculates the statistical summaries without rerunning
the simulations. See [paper setup](paper/README.md) for details.

## Development

```sh
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pyright
uv run --locked python -W error::FutureWarning -m unittest discover -s tests -v
```

Python 3.12, dependency versions, formatting, type checks, and CI are configured
in `.python-version`, `pyproject.toml`, and `uv.lock`. The bundled third-party code
is kept unchanged and excluded from formatting and type cleanup.

## License and attribution

Project code: [MIT License](LICENSE), Enrico Bianchi. The apportionment routines
come from [Martin Lackner's apportionment library](https://github.com/martinlackner/apportionment)
and retain their [MIT license](licenses/apportionment-MIT.txt). See [NOTICE](NOTICE)
and [data provenance](data/README.md) for the retained third-party material.
