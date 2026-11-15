# Revision and source audit

Original author: Enrico Bianchi. Original study: January 2021.
Editorial/mathematical revision: 15 November 2026.

## Preserved material

The original PDF remains unchanged at `../docs/electoral-college-paper.pdf`.
The source project downloaded from the owner's Overleaf project is retained
in `archive/2021-overleaf/`, with descriptive filenames. Only filenames and the
corresponding bibliography/figure paths in `paper.tex` were changed; the original
prose, equations, bibliography entries, and image contents are preserved.
See the archive README for the filename mapping. Every figure matches its
original repository counterpart.
No full 10,000-trial reproduction was run for this revision. Reported 2021
percentages and figures remain explicitly labelled historical.

## Substantive corrections and clarifications

| Original issue | Treatment in this edition |
| :-- | :-- |
| "Biggest democracy" and contemporary political commentary | Replaced by a neutral introduction to the two-stage aggregation mechanism. |
| Repeated grammatical errors and unclear group/candidate labels | Rewritten throughout; probabilities consistently refer to a designated candidate, with legacy-label discrepancies disclosed. |
| Non-rejection of a fair-coin null described as equivalence of electoral systems | Restricted to what the binomial tests assess; a paired winner-disagreement study is identified as a separate requirement. |
| Biased group described as having a 50% higher first-half assignment probability | Code reroutes with probability 0.25: first-half probability is 0.625 instead of 0.5, a 25% relative increase. |
| Distribution script biases group index 4; prose describes the first group; synthetic optimisation biases index 0 | No directional party label is assigned to the reported 5,841-win count. The discrepancy is recorded rather than silently reconciled. |
| 5,841 wins out of 10,000 assigned p = 5.579e-47 | Exact two-sided Binomial(10000, 0.5) test gives approximately 1.052e-63. The reported count is retained; the calculation is corrected. |
| Undefined y variable and population inequality in printed model | Matched to implemented population conservation: sum(z) = N5. |
| Repeated X1j coefficient in the printed margin | Corrected to X4j, matching the voting probabilities and code. |
| Missing state subscripts and ambiguous coalition indicator | Rewritten with an exclusion indicator e_j, matching the implementation. |
| Expected margin called a probability or proportional to one | Defined as expected votes above half the state population; variance and the surrogate's limitations are explained. |
| Coalition of at least k/2 called sufficient to win | Disclosed that 538 electors permit 269 under the legacy constraint; a strict-majority variant is shown separately. The implementation is not changed in this paper-only pass. |
| Rounded continuous populations treated as exactly conserved | Rounding limitation disclosed; an integer formulation is identified as a future scientific change. |
| Fixed-weight optimisation followed by reapportionment | Distinguished explicitly for synthetic experiments. |
| All observed wins described as near-certainty | Rephrased as empirical outcomes; an illustrative exact confidence bound is provided. |
| Historical five-group US construction treated as validation or forecasting | Described as a heuristic based on aggregate returns, not identified individual preferences or a forecast. |
| State ranking interpreted as a general swing-state finding | Limited to the archived model output. |
| Fixed seed presented as sufficient for exact reproduction | Toolchain and solver differences are now stated. |

## Citation audit

- Original report: verified against the preserved six-page PDF and recovered
  Overleaf source. The bibliography uses an immutable Git commit URL.
- Hinich and Ordeshook (1974): title, journal, volume/issue, and pages match the
  recovered bibliography and the author's University of Texas CV.
- Balinski and Young (1978): journal metadata and DOI verified on SIAM's site.
- Janson and Linusson (2012): journal citation and DOI verified through Cambridge;
  the accessible author preprint is also linked.
- Electoral College mechanics: replaced vague background references with the
  National Archives' description. The 538/270 threshold and Maine/Nebraska
  exceptions are cited directly.
- Historical data: FEC's official results collection is linked. This is not a
  claim that the retained extracts have been independently re-audited. The
  original 2020 reference was a reporting-dates page; `../data/README.md`
  preserves that limitation.
- Statistical calculations: current SciPy `binomtest` and exact confidence
  intervals. Uniform/Gaussian raw counts are not invented from rounded p-values.
- Software: Martin Lackner's apportionment project, PuLP, and HiGHS have direct
  project references. Authorship of the experiments remains Enrico Bianchi's.
- The incomplete R. T. Miller (2011) record, the opinion article on abolition,
  and Wikipedia swing-state link are not needed for the revised claims and are
  omitted from the new bibliography; their original entries remain archived.

## Scope of this revision

This revision improves exposition and corrects verifiable errors. It does not
re-estimate a real election, recover missing raw logs, or
change the simulation/optimisation code. Future changes to the majority rule,
integrality, or statistical design should be versioned as new experiments.
