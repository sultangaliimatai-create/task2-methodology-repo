# P655 revision 2.0 | Verification record

## Scope

The [GitHub baseline](https://github.com/sultangaliimatai-create/task2-methodology-repo/tree/f2adb0801c3966d13ffe99ad318858eae1715f51/Final_Exam) passed 46 file hashes and reproduced from the provided workbook. This revision updates the paper, pitch, reviewer response, analysis, data access and checks. The baseline commit identifies the prior version only. Use the commit containing this revision when citing the final submission.

## Survey evidence

The [DataCite record](https://api.datacite.org/dois/10.5281/zenodo.24116589) identifies Torun and Zorlu, 2026, CC BY 4.0. The direct Zenodo download returned HTTP 403 in the test environment. All four public [IRW tables](https://itemresponsewarehouse.org/tables/torun_2026_academic_procrastination/) were retrieved from Redivis. After alignment and recoding, all 42,825 questionnaire entries and 2,855 background fields agreed with the supplied workbook, including one missing platform. IRW derives from the same deposit. It cannot confirm timestamps, original file bytes, identity, recruitment or ethics procedures. No survey observations were simulated or imputed.

## Execution and cross-checks

Two runs with pinned dependencies passed all eight unit tests and numerical verification. The supplied workbook took 10.63 seconds and the online fallback took 46.64 seconds, excluding installation. Timings depend on the environment. The public logs record the second run. The processed records, fold assignments and numerical results agreed. The comparison uses the ordered, normalized survey digest described in README.md.

- Table I counts are 59, 323, 165 and 24. Mean scores are 2.419, 2.740, 2.903 and 3.154. The 4+ versus under-1-hour Welch difference is 0.515 with 95% CI [0.307, 0.723].
- Pearson r is 0.508 [0.444, 0.566]. A separate SciPy calculation reranked every resample and reproduced the paired Spearman gap of 0.305854 [0.216150, 0.392519] using seed 42 and 2,000 draws. Four tied duration bins limit the comparison.
- Table II and slide 3 agree. Out-of-fold RMSEs are 0.674 for the training mean, 0.669 for demographics, 0.581 for symptoms and 0.572 for both. Each uses the same grouped folds. This is internal validation on a single partition. The differences are descriptive.
- Table III uses simulation only. Null rejection frequencies are 6.35% and 5.45% for Pearson and Welch. The original seven-person heavy group limits precision. The empirical and generated scores have different definitions.

## Assessment evidence

The four-page IEEEtran paper and Response_Letter.md cover both P655 reviews (five major and four minor points from reviewer 1, six from reviewer 2). Alternative figure choices and the named exam version are explained. Check any separate Task 5 commitments against the original correspondence. The reproducibility package contains code, pinned direct dependencies, logs, reference values and checksums. Verify checksums before rerunning, since logs change. The four-slide talk is designed for five minutes followed by three minutes of questions. ABET 3.2 requires live communication. ABET 4.3 requires explaining limitations, attribution, trade-offs and responsible claims. Delivery and individual answers remain unassessed.
