# P655 | Response to both reviewers
**Imatai Sultangali and Muzappar Shyntas | Revision 2.0**

Thank you for identifying where the original simulation could support a methodological claim and where it could not support an empirical one. Following instructor feedback, we now analyze an existing student survey as the main study. Section IV retains the original simulation separately. The survey and simulation use different measures and cutoffs. We report both without pooling them.

## Reviewer 1 | Major revision

**M1. Reproducibility.** Section VI and the README identify the repository and map all tables and figures to generated files. Revision 2.0 includes pinned packages, a SHA-256 manifest, reference outputs and raw run logs. The public workflow can retrieve four IRW tables when Zenodo blocks direct access. We also tested the original workbook. Both paths produced the same numerical results. The final exam requires named authors and a public repository. We preserve reviewer anonymity and omit respondent-level files from the public package.

**M2. Calibration beyond one seed.** Section IV and Table III retain seed 42 and add 2,000 matched pairs of datasets. Each null outcome omits both exposure terms. We report quantiles, group counts and rejection rates. Under the null, Pearson rejected in 6.35% and Welch in 5.45% of draws. We acknowledge the excess for Pearson. The scenarios share random inputs, so we do not treat them as independent samples.

**M3. Contrast uncertainty.** In Section IV, the original correlation is .308 with Fisher interval [.136, .462]. The original heavy-minus-baseline estimate is .678 with Welch interval [−.160, 1.515]. We report the three standard deviations. For the survey, Table I and Section III report group SDs, mean intervals, direct contrast intervals and a paired comparison of rank correlations. The synthetic contrast remains inconclusive.

**M4. Fit, uncertainty and influence.** Sections II–IV and Fig. 2 specify least squares and 2,000 paired resamples for pointwise bands. For seed 42 the rank correlation is .301, dropping the maximum exposure gives .257, and no score hits an endpoint. The synthetic log also reports the quadratic test and Cook's distance. The marginal estimate includes the during-study pathway. For the survey we report curvature, influence, rank sensitivity, overlap and demographic adjustment without causal interpretation.

**M5. Validation.** Section IV and simulation.py restrict generated inputs to 0–8 hours and scores to 1–5. The binary indicator maps 1 to Yes and 0 to No. Invalid or incomplete rows are removed before keeping the first valid instance of each ID. test_simulation.py exercises missing columns, missing values, invalid ranges, labels, duplicates and thresholds. Survey checks are separate.

### Minor points

- **m1.** Section I starts with references [1]–[4]. Section II introduces [5]–[7] in order.
- **m2.** Equations (1)–(4) use mathematical subscripts, aligned numbering and a separate null-hypothesis sentence.
- **m3.** Figure captions appear below the plots. The paper replaces the old workflow diagram with survey distributions and uses the remaining figures for the fitted association and simulation uncertainty. The original workflow remains in the simulation directory.
- **m4.** Section I lists the contributions as bullets and states the measurement gap.

## Reviewer 2 | Minor revision

1. **Group imbalance.** Section IV retains seven heavy viewers at seed 42. The repeated simulation averages 17.0345 and only 0.45% of draws contain seven or fewer.
2. **Ordered group means.** Table I, Fig. 1 and Section III describe group ordering. Only the specified high versus low contrast receives a Welch test within each analysis. We make no omnibus or all-pairs inference.
3. **Programmed association.** Section IV explicitly limits simulated p-values to their generator. Survey results are observational.
4. **Table intervals.** The Table I note distinguishes mean intervals from direct differences.
5. **Figure intervals.** Fig. 2 and Section III describe the fitted line and pointwise participant bootstrap. Section IV distinguishes the original generated-record resampling.
6. **DOI punctuation.** The bibliography uses consistent DOI formatting and updated first-citation order.
