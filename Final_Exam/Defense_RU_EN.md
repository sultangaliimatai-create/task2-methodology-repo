# Final exam — defense guide
Imatai Sultangali / Myzappar Shyntas — 5 min pitch + 3 min Q&A

## Slide 1 — Imatai (0:00–1:00)
**EN:** Our research examines short-video use and academic procrastination. In the previous task we analyzed simulated records, but those cannot establish an empirical association. For the final exam we use a published survey by Torun and Zorlu, containing 571 Turkish university students. Our contribution is a reproducible secondary analysis with uncertainty estimates, sensitivity checks and a separate simulation benchmark. We did not collect the survey ourselves. Our questions concern addiction scores, viewing-duration categories, robustness of the association, and the behavior of statistical tests under controlled simulations.

**RU:** Мы исследуем связь просмотра коротких видео с академической прокрастинацией. Ранее использовали симуляцию, но она не доказывает связь у настоящих студентов. Теперь анализируем опубликованные 571 анкету турецких студентов. Наш вклад — воспроизводимый вторичный анализ, интервалы, проверки устойчивости и отдельный симуляционный эксперимент. Мы не проводили этот опрос сами.

## Slide 2 — Imatai (1:00–2:30)
**EN:** The dataset has 81 columns, including 75 questionnaire items. The addiction scale has ten items and the procrastination scale has nineteen. We convert Turkish response categories into ordered numbers and reverse seven positive study-habit items so higher scores consistently mean more procrastination. We compute mean scores, not invented responses. One missing platform is irrelevant to our models. We keep two identical answer patterns because timestamps differ, and repeat the analysis without them. The original survey reports four viewing categories, so we do not pretend to know exact hours. We use Cronbach's alpha for internal consistency, Pearson for linear association between composites, Spearman for ranks, 2,000 bootstrap resamples for intervals, Welch for the high versus low duration comparison, and HC3 regression for demographic adjustment. The original positive and null generators are evaluated separately.

**RU:** В данных 81 столбец, включая 75 вопросов. Шкала зависимости — 10 вопросов, прокрастинации — 19. Переводим ответы в числа и инвертируем семь позитивных вопросов. Точное количество часов неизвестно, поэтому используем категории и ранги. Один пропуск платформы не влияет на модели. Два одинаковых набора ответов оставляем, проверяя результат без них. Alpha проверяет внутреннюю согласованность, Pearson — линейную связь, Spearman — монотонную, Welch — разницу средних, bootstrap — неопределённость, регрессия — связь с учётом пола, курса и дохода.

## Slide 3 — Myzappar (2:30–4:00)
**EN:** Addiction and procrastination have alpha values of 0.859 and 0.893. Pearson's r is 0.508, with a 95% interval from 0.444 to 0.566. Spearman's rho is 0.518. Viewing duration itself has a weaker rank correlation of 0.212. Mean procrastination rises from 2.419 for under one hour to 3.154 for seven hours or more. The high-duration group, four hours or more, exceeds the low-duration group by 0.515 points; its Welch interval is 0.307 to 0.723. The adjusted addiction coefficient is 0.490. In identical five-fold splits, the combined model reduces held-out RMSE from 0.674 for a mean-only baseline to 0.572. Duplicate response patterns share a fold. Excluding repeated patterns changes r only to 0.506. These findings are associations, not proof of causation. The four group means do not establish that every pair differs.

**RU:** Alpha двух главных шкал — 0,859 и 0,893. Pearson r=0,508, CI 0,444–0,566. Spearman 0,518; для времени просмотра rho=0,212. Средний балл возрастает от 2,419 до 3,154. Группа от 4 часов отличается от группы менее часа на 0,515, CI 0,307–0,723. Коэффициент регрессии с контролем демографии 0,490. В пяти одинаковых разбиениях RMSE снизилась с 0,674 у среднего до 0,572 у совместной модели; совпадающие ответы находятся в одном фолде. Исключение совпадающих ответов почти ничего не меняет. Это связь, не причинность.

## Slide 4 — Myzappar (4:00–5:00)
**EN:** We also retained the previous simulation as a benchmark, with 2,000 samples under each scenario. Under the null, Pearson rejects in 6.35% and Welch in 5.45%, close to but not exactly the nominal 5%. This is a methodological result, not a result about students. The survey is cross-sectional, self-reported, and may contain confounding and overlapping item content. We cannot generalize to Kazakhstan or infer causality. Our audited release documents the source, scoring, scripts and expected results. Future research should use longitudinal measurements and objective viewing logs. In conclusion, we found a positive association in real published survey records and transparently assessed the reliability of the analytical workflow.

**RU:** Симуляция осталась отдельно: по 2000 выборок в положительном и нулевом сценариях. Ложноположительные результаты Pearson — 6,35%, Welch — 5,45%. Анкеты поперечные и самоотчётные; возможны смешивающие факторы и пересечение содержания вопросов. Нельзя утверждать причинность или обобщать на Казахстан. В комплекте есть воспроизводимый анализ; GitHub нужно проверить после публикации. В будущем нужны продольные данные и реальные логи времени просмотра.

## Q&A (both)
| Question | Answer (EN) | Ответ (RU) |
|---|---|---|
| Are these real data? | Published survey records, 571 students; secondary analysis, DOI 10.5281/zenodo.24116589. We did not recruit them. | Да, опубликованные ответы; не наш опрос. |
| Why retain synthetic data? | Only to evaluate calibration and seed sensitivity, not empirical evidence. | Только проверка тестов, отдельно от реальных данных. |
| Why not Pearson for hours? | Only ordered bins are reported, not exact hours. Spearman uses ranks. | Нет точных часов, поэтому ранги. |
| What is reverse coding? | For 1–5 positive items, use 6 minus original score. | Чтобы все вопросы имели одно направление. |
| What is alpha? | Internal consistency, not validity or causation. | Согласованность вопросов, не доказательство валидности. |
| Why Welch? | Allows unequal variances and unequal sample sizes. | Не требует равных дисперсий. |
| What is a confidence interval? | An interval produced by a procedure with nominal long-run coverage; not a probability that this fixed parameter lies inside. | Интервал неопределённости оценки; при повторениях метод имеет номинальное покрытие 95%. |
| What does p-value mean? | Probability of a result at least as extreme under the null and assumptions, not probability the null is true. | Вероятность не менее экстремального результата при H0 и предпосылках. |
| Why HC3? | Robust standard errors under heteroskedasticity. | Устойчивые стандартные ошибки при неравных дисперсиях остатков. |
| Does r=.508 prove cause? | No; reverse causation, confounding and common measurement may explain part of it. | Нет, возможны обратная связь и смешивающие факторы. |
| Why keep duplicates? | Identical answers are not proof of duplicate people. Sensitivity r=.506. | Не доказано, что это один человек; результат устойчив. |
| Why is the self-control score exploratory? | Original scoring manual was unavailable; direction was inferred from wording. | Ключ оригинальной шкалы не подтверждён, поэтому только дополнительный анализ. |
| What is your own contribution? | Reproducible scoring and analysis, direct intervals, diagnostics, adjusted associations and separate simulation benchmark. | Обработка, статистика, проверка устойчивости и воспроизводимость, не сбор анкет. |


## Additional defense questions
| Question | Answer (EN) | Ответ (RU) |
|---|---|---|
| What is the baseline? | Mean-only prediction; compare demographic-only, addiction-only, combined OLS on identical folds. RMSE is on the held-out folds. | Базовая модель — среднее; сравниваем с демографией, зависимостью и совместной моделью на одинаковых фолдах. |
| Why group repeated response patterns? | To avoid a matching row appearing in both training and test. | Чтобы совпадающие ответы не попали и в обучающую, и в тестовую часть. |
| Did you independently authenticate every participant? | No. The uploaded workbook matches the indexed public dataset description; the source DOI could not be downloaded independently during audit. | Нет. Метаданные совпадают с открытым индексом, но исходник по DOI повторно скачать не удалось. |
| What if scale items overlap? | Excluding addiction items 2, 5 and 6 still gives r=.474; that modified score is exploratory. | После исключения трёх вопросов остаётся r=.474; это проверка устойчивости, не новая валидированная шкала. |
| What is the trade-off? | Simple models are interpretable; combined models improve internal RMSE but may overfit and cannot establish causation. | Простые модели понятнее; совместная точнее внутри выборки, но не доказывает причинность. |
