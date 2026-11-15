# Paper

`paper.qmd` is the editable source. Quarto compiles it with Typst to PDF and
produces self-contained HTML with equations, citations, and a table of contents.

## Build

Install [Quarto 1.11.9](https://quarto.org/docs/get-started/), then run from the
repository root:

```sh
uv sync --locked
uv run python paper/build.py
```

This updates `paper.pdf` and `paper.html` at the repository root. The builder
uses an installed `quarto`, or `.tools/quarto/bin/quarto` when present.
CI uses the same pinned release and uploads both formats as an artifact.

The build calculates exact binomial statistics from `results.json`; it does not
run the election simulations. That file contains reported summaries, not raw
trial logs. The paper documents the resulting reproducibility limits.

## Edit

Edit prose in `paper.qmd`, citations in `references.bib`, and selected figures
in `figures/`. Styling lives in `_quarto.yml`, `style.typ`,
`typst-template.typ`, and `style.css`. Use `quarto preview paper` for a live
preview when Quarto is on your PATH.

Experiments write to the repository's ignored `results/` directory, or the path
passed with `--output`. To update the paper's results, select the corresponding
figures and update the summary counts and captions together before rebuilding.
