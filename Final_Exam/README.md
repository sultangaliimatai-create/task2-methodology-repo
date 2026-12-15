# Final exam: short-video use and academic procrastination
Imatai Sultangali and Myzappar Shyntas

## Data provenance
Secondary analysis of 571 published Turkish university-student questionnaire records, not a survey collected by the authors. Torun, H., & Zorlu, E. (2026). *The relationship between short-video addiction and academic procrastination: The serial mediating roles of self-control and impulsivity* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24116589 (CC BY 4.0 as indexed by Item Response Warehouse). Original Turkish file: https://zenodo.org/records/24116589 . Codebook: https://itemresponsewarehouse.org/tables/torun_2026_academic_procrastination/ . Original workbook SHA-256: b09c78d4d5b3d7408fa99418ab4b3d2d3664990b6c4ff9a7e23590194f690490. Local copy `data/source.xlsx` is unmodified. For public GitHub reproduction, download the workbook from the source and save as `data/source.xlsx`. The script attempts this automatically if absent; if the source is temporarily unavailable, use the supplied local workbook. The workbook matches the indexed description (571 respondents, four scales) and the uploaded file byte-for-byte. Direct DOI download was unavailable during the audit; neither authenticity of each response nor the original recruitment/ethics procedures can be independently certified. Do not publish raw/processed respondent-level records, timestamps or claim original recruitment.

## Reproduction (tested with Python 3.13.5)
From this directory:
```sh
python -m pip install -r requirements.txt
python run_all.py
```
`run_all.py` runs the empirical and simulation scripts, eight unit tests, and numerical verification, writing logs in `results/`. The first script writes numeric English-column data and a bilingual source-column codebook, group statistics, metrics and plots; the second separately reproduces the original synthetic demonstration and positive/null Monte Carlo experiment. `data/processed_english.csv` has ordinal category ranks, not invented exact viewing hours. It omits timestamps. Reverse scoring is applied before computing mean scale scores; self-control scoring is exploratory based on item wording because an original scoring manual was not available. Academic procrastination scoring uses Çakıcı's 7 positive items (1,4,7,9,11,13,17); BIS-11 reverse items follow https://www.impulsivity.org/measurement/bis11/. No questionnaire items are missing; one missing platform value does not affect analysis. Two identical response patterns (different timestamps) are retained, with exclusion as sensitivity analysis. No causal claim.

## Files
- `analysis.py`: empirical data preparation, reliability, correlations, bootstrap, Welch, regression, diagnostics and plots.
- `simulation.py`: previous synthetic benchmark, never mixed with survey records.
- `results/`: expected empirical outputs.
- `simulation/`: separate benchmark outputs.
- `paper/`: IEEE source and PDF.
- `Final_Pitch.pptx`, `Response_Letter.md`, `Defense_RU_EN.md`: final exam materials.


## Baselines and checks
The intercept-only baseline, demographic-only model, addiction-only model and combined model use the same five folds; identical response patterns are kept together (seed 2026). CV RMSE is internal validation, not independent external validation. `expected/` contains frozen numeric references; `verify_results.py` checks output agreement and independently recomputes Pearson, alpha and Welch and checks Monte Carlo frequencies. Removing addiction items 2, 5, 6 is an exploratory overlap sensitivity check, not a validated alternative scale.

## Publication status
At final audit the original repository was public but GitHub API writes returned HTTP 403. The local package is ready; public release is not yet posted. See `AUDIT_REPORT.md`. Upload the public-only package as `Final_Exam/` and record the actual commit SHA.
