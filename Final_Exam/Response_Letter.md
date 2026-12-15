# Response to reviewers — P655
**Final revision:** we use a published real survey as the primary analysis, following instructor feedback. The original synthetic exercise is retained as a separate benchmark. The estimates, group definitions and measurement instruments are not interchangeable. No claim of original recruitment is made.

## Reviewer 1 (Major Revision)
| Comment | Response / location in revised paper |
|---|---|
| M1 Independent reproducibility | Sec. VI and README: source DOI, workbook SHA-256, pinned dependencies, scripts, expected outputs, run logs and independent verification. Public repository was read successfully but publication was blocked by HTTP 403; a public-only upload package is supplied. No claim of a published final revision or pinned GitHub commit until upload succeeds. |
| M2 Multiple simulations, null generator | Sec. IV: retained seed 42, 2,000 paired scenario draws per condition, both exposure terms removed in null. Table III gives rejection rates, correlation and contrast quantiles, and heavy-group counts. |
| M3 Contrast uncertainty | Sec. III/Table I: survey SDs and intervals, direct Welch difference interval and Pearson Fisher/bootstrap intervals. Sec. IV and simulation/results also report the original seed-42 difference and r intervals and group SDs. |
| M4 Figure/model assumptions | Sec. II–III: participant-pair bootstrap pointwise band, quadratic term, Cook's distance, rank sensitivity; adjusted regressions are associational. Table II compares mean-only, demographic-only, addiction-only and combined models using identical grouped folds. |
| M5 Validation | Sec. II: missingness, duplicate patterns, ordinal duration and scoring checks; four survey tests plus independent numerical and fold verification. Original simulation cleaning and test cases retained. |
| m1 Citation order | Numbered references in first-use order. |
| m2 Equation layout | LaTeX equations and mathematical subscripts. |
| m3 Figure readability | Three figures with captions below, four pages. |
| m4 Contributions | Bulleted list in Introduction. |

## Reviewer 2 (Minor Revision)
| Comment | Response / location |
|---|---|
| Seed-specific imbalance | Sec. IV, repeated streams and distribution of heavy counts. |
| Ordered means vs. pairwise inference | Sec. II–III, one specified high/low contrast; other category means descriptive; no omnibus claim. |
| Generator-imposed signal | Sec. IV, separate from observed survey associations. |
| Table CI note | Table I explicitly says group mean intervals are not differences. |
| Figure 2 interval | Fig. 2 and Sec. III identify participant-level paired bootstrap, fitted least-squares line, pointwise band. |
| DOI punctuation | Standardized bibliography. |

The scoring of self-control remains exploratory because the original scoring manual was not available. The study does not estimate mediation or causal effects. The source sampling and ethics procedures were not independently confirmed.

The original Task 5 response letter (if separately submitted) was not provided; this response maps every supplied reviewer comment, but alignment with any additional earlier promises requires checking that document.
