# Editable paper

`paper.qmd` is the source of the revised article. Quarto compiles it through
Typst to PDF, and also generates a self-contained HTML version with equations,
links, and a table of contents. The original PDF and recovered Overleaf source
remain available as historical material.

## Build

Use Quarto **1.11.9** (which includes Typst) and the repository's locked Python
environment. Install Quarto from https://quarto.org/docs/get-started/ if needed.

From the repository root:

```sh
uv sync --locked
uv run python paper/build.py
```

The builder uses an installed `quarto`, or the ignored local compiler under
`.tools/quarto/` when present. It recalculates the exact binomial audit from
`historical-results.json`, renders both formats, and updates:

- `docs/electoral-college-paper-revised.pdf`
- `docs/electoral-college-paper.html`

It does **not** run the election simulations. Editing prose therefore does not
trigger expensive experiments. The paper references the recovered original
figures directly. Updating a citation is reflected at the next build.
The archive is kept as a historical reference and is not overwritten by experiments. The JSON stores historical summaries, not new experiment output.

After the first build, `quarto preview paper` provides a live preview when Quarto
is on your PATH. Styling is limited to `_quarto.yml`, `style.typ`, `typst-template.typ`, and `style.css`.
Add or correct citations in `references.bib`. Consult `revision-notes.md` for the
scientific corrections, source checks, and remaining limitations.

CI installs the pinned Quarto release, builds the paper without rerunning
experiments, and uploads the resulting PDF and HTML as a workflow artifact.

## Where experiment figures belong

The recovered sources live in `archive/2021-overleaf/`. Keep them separate from
new experiment output. The existing experiment commands already write to the
repository's `results/` directory, or the directory passed with `--output`.

For a future edition with new results, reference explicitly selected files from
`results/` in the paper and update the reported statistics and captions together.
Relative file references or a small build-time copy step are preferable to
filesystem symlinks: they are portable and work in CI. Automatically replacing
historical figures with the latest run would mix different experiment versions.
The present edition intentionally continues to use the archived 2021 figures.
