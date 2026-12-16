# Short-video use and academic procrastination
Imatai Sultangali and Muzappar Shyntas · P655 · Revision 2.0

[Paper](paper/main.pdf) · [Slides](Final_Pitch.pptx) · [Reviewer responses](Response_Letter.md) · [Verification](AUDIT_REPORT.md)

## Run from Final_Exam
Use Python 3.12 in a fresh virtual environment. Tested with 3.12.16. The repository root contains earlier coursework with its own requirements. Download the entire repository, then change into this directory.

```sh
python -m pip install -r requirements.txt
python run_all.py
```

The first run needs internet for dependencies and public source tables unless already installed and cached. Allow a few minutes. Each step writes a separate log in results/. The final line must say “All checks passed”. If a step fails, open its log. Check release hashes before running because logs, environment information and generated images can change.

## Source and availability
H. Torun and E. Zorlu (2026), The relationship between short-video addiction and academic procrastination: The serial mediating roles of self-control and impulsivity. [Zenodo](https://doi.org/10.5281/zenodo.24116589), [DataCite metadata](https://api.datacite.org/dois/10.5281/zenodo.24116589), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Secondary analysis of 571 Turkish student records. We recoded response labels and computed scale scores. We did not recruit respondents.

1. For offline data access place the original **Çalışma verileri.xlsx** at `data/source.xlsx` without opening and resaving it. Original file SHA-256: `b09c78d4d5b3d7408fa99418ab4b3d2d3664990b6c4ff9a7e23590194f690490`. A local file with a different hash fails validation.
2. Without the workbook, survey_source.py checks the local IRW cache. If incomplete it tries Zenodo and, on failure or a changed download, retrieves the four [Item Response Warehouse](https://itemresponsewarehouse.org/tables/torun_2026_academic_procrastination/) v4.0 tables from Redivis. The [IRW ingestion script](https://github.com/ben-domingue/irw/blob/main/data/torun_2026_short_video_procrastination.py) documents the row order and codes. The script retains the validated cache under data/irw/. If the network is unavailable, use the original workbook.
3. Both paths verify the same digest over 571 ordered rows of 80 fields, excluding timestamps. The public route uses data/codebook.csv to restore the original item headers. Keep this file. The IRW tables omit timestamps. The original file hash applies only to the Excel route. See AUDIT_REPORT.md for limitations. Keep source files, local caches and respondent-level outputs out of Git.

## Reproduction map
| Paper | Generated output |
|---|---|
| Table I and Fig. 1 | results/groups.csv and figures/groups.png |
| Section III and Fig. 2 | results/metrics.json and figures/association.png |
| Table II | results/baselines.csv and local results/cv_folds.csv |
| Table III and Fig. 3 | simulation/results/monte_carlo_summary.csv and simulation/figures/robustness.png |
| Original synthetic example | simulation/results/metrics.json and simulation/results/group_summary.csv |

For the paper use a LaTeX installation with IEEEtran, amsmath, graphicx, booktabs, hyperref and url. From paper/ run `pdflatex main.tex` twice. The submitted PDF is prebuilt. No trained weights are required.

## Analysis
`run_all.py` runs the empirical and simulation scripts, eight unit tests, and numerical verification, writing logs in `results/`. The first script writes numeric English-column data and a bilingual source-column codebook, group statistics, metrics and plots; the second separately reproduces the original synthetic demonstration and positive/null Monte Carlo experiment. `data/processed_english.csv` has ordinal category ranks, not invented exact viewing hours. It omits timestamps. Reverse scoring is applied before computing mean scale scores; self-control scoring is exploratory based on item wording because an original scoring manual was not available. Academic procrastination scoring uses Çakıcı's 7 positive items (1,4,7,9,11,13,17); BIS-11 reverse items follow https://www.impulsivity.org/measurement/bis11/. No questionnaire items are missing; one missing platform value does not affect analysis. Two identical response patterns (different timestamps) are retained, with exclusion as sensitivity analysis. No causal claim.

## Files
- `analysis.py`: empirical data preparation, reliability, correlations, bootstrap, Welch, regression, diagnostics and plots.
- `simulation.py`: previous synthetic benchmark, never mixed with survey records.
- `results/`: expected empirical outputs.
- `simulation/`: separate benchmark outputs.
- `paper/`: IEEE source and PDF.
- `Final_Pitch.pptx`, `Response_Letter.md`: final exam materials.


## Baselines and checks
The intercept-only baseline, demographic-only model, addiction-only model and combined model use the same five folds; identical response patterns are kept together (seed 2026). CV RMSE is internal validation, not independent external validation. `expected/` contains frozen numeric references; `verify_results.py` checks output agreement and independently recomputes Pearson, alpha and Welch and checks Monte Carlo frequencies. Removing addiction items 2, 5, 6 is an exploratory overlap sensitivity check, not a validated alternative scale.


For the paired Spearman contrast we rerank both predictors and the shared outcome in each of 2,000 respondent resamples. The percentile interval is exploratory. Predictions use a single five-fold partition. The four RMSEs are also recomputed with NumPy least squares. Simulated data are never included in the survey estimates.
