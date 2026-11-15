"""Recalculate the statistical summaries and render the paper."""

import json
import pathlib
import shutil
import subprocess

import scipy.stats

DIRECTORY = pathlib.Path(__file__).resolve().parent


def scientific(value: float) -> str:
    coefficient, exponent = f"{value:.3e}".split("e")
    return f"${coefficient} \\times 10^{{{int(exponent)}}}$"


def build() -> None:
    results = json.loads((DIRECTORY / "results.json").read_text())
    trials = results["trials"]
    wins = results["biased_reported_wins"]
    test = scipy.stats.binomtest(wins, trials, p=0.5)
    interval = test.proportion_ci(confidence_level=0.95, method="exact")
    all_wins = results["illustrative_all_win_trials"]
    lower = scipy.stats.binomtest(all_wins, all_wins).proportion_ci(confidence_level=0.95).low
    pvalue = scientific(test.pvalue)
    text = f"""| Assignment | Reported count | Two-sided p-value |
| :-- | :-- | --: |
| Uniform | Not reported | {results["uniform_reported_pvalue"]:.3f} (reported) |
| Gaussian | Not reported | {results["gaussian_reported_pvalue"]:.3f} (reported) |
| Group-dependent | {wins:,} wins in {trials:,} trials | {pvalue} (exact test) |

: Reported summaries and an exact binomial test. {{#tbl-distributions}}

For the biased count, the estimated win rate is {100 * wins / trials:.2f}%,
with an exact 95% binomial confidence interval of
{100 * interval.low:.2f}% to {100 * interval.high:.2f}%.
These calculations use the reported summary counts; they do not rerun the simulations.

For perspective, {all_wins:,} wins in {all_wins:,} independent trials would give an exact
two-sided 95% confidence interval with lower endpoint {100 * lower:.2f}%,
rather than proving that the true win probability is 100%.
"""
    (DIRECTORY / "_statistics.qmd").write_text(text)
    quarto = shutil.which("quarto")
    if quarto is None:
        local = DIRECTORY.parent / ".tools/quarto/bin/quarto"
        if not local.is_file():
            raise RuntimeError("Install Quarto 1.11.9: https://quarto.org/docs/get-started/")
        quarto = str(local)
    subprocess.run([quarto, "render", str(DIRECTORY), "--to", "all"], check=True)
    for filename in ["paper.pdf", "paper.html"]:
        shutil.copy2(DIRECTORY / "_build" / filename, DIRECTORY.parent / filename)


if __name__ == "__main__":
    build()
