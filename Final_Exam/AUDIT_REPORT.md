# Финальный аудит проекта — 15 декабря 2026
Imatai Sultangali / Myzappar Shyntas. Версия Final Exam (audited).

## Решение о готовности
Локальный комплект пригоден для сдачи после обязательной публикации на GitHub, проверки первоисточника преподавателем и репетиции. Оценка 100/100 не гарантируется. Аудит не заменяет независимое рецензирование. Основание: Exam.docx, Abet Indicators.docx, исходная статья Task 4 и обе рецензии P655. Отдельный ранее сданный Response Letter Task 5 не предоставлен; сверка выполнена с самими отзывами, а не с неизвестными обещаниями из него.

## Exam: все восемь критериев (100 баллов)
| Критерий | Вес | Статус и доказательство |
|---|---:|---|
| Methodological & Analytical Rigor | 25 | Выполнено в локальном комплекте: RQ1–3, валидированные правила кодирования основных шкал, Pearson/Spearman, Welch, bootstrap, HC3, четыре модели на одинаковых фолдах (Table II), ограничения. Анализ исследовательский, не причинный. |
| Peer Review Integration | 25 | Все замечания двух предоставленных рецензий отражены в Response_Letter.md; четыре страницы IEEE, ссылки в порядке первого цитирования, три фигуры. Публикация/закрепление версии и сверка с ранее обещанными правками остаются открытыми. |
| Code Quality & Documentation | 10 | analysis.py, simulation.py, README, закреплённые версии библиотек, отдельная подготовка данных, run_all.py, тесты и codebook. |
| Reproducibility | 10 | Чистый повторный расчёт локально, expected/ и verify_results.py, сырые логи и проверка чисел. Публичная доступность новой версии не подтверждена; DOI не удалось независимо скачать. |
| Time Management & Structure | 5 | 4 слайда и текст на 1 + 1.5 + 1.5 + 1 мин; реальный тайминг требует репетиции. |
| Slide Design & Visuals | 5 | 4 слайда, визуализация данных и Monte Carlo, сравнение RMSE, рендер PDF визуально проверен. |
| Technical Mastery | 10 | В Defense_RU_EN.md есть вопросы/ответы и объяснение методов; фактическое знание оценивается на защите. |
| Critical Defense | 10 | Подготовлены ответы о происхождении данных, ограничениях, повторных ответах, причинности, кодировании, baseline и воспроизводимости; фактическая дискуссия не проверена. |

Английская версия Exam требует ровно 4 страницы, русская допускает 4–5; выбрано 4. Для финала 5 минут + 3 минуты Q&A; 7–10 минут из ABET 3.2 относятся к промежуточному заданию, а не к финалу.

## ABET PI 3.2: Oral Communication and Audience Awareness
Каждый критерий весит 25% компонента PI 3.2. Не выставляем баллы за выступление, которого ещё не было.
| Критерий | Доказательство | Что проверить при репетиции |
|---|---|---|
| Presentation Organization & Logical Flow | Слайды 1–4: gap → метод → результаты → ограничения; сценарий разбит по времени. | Ровно 5 минут, плавная передача слова. |
| Verbal Delivery & Speaking Style | Полный текст RU/EN, термины и вопросы. | Не читать слайды, темп, чёткая речь, зрительный контакт. |
| Audience Adaptation & Visual Translation | Scatterplot с CI, boxplot по группам, графики Monte Carlo; цифры и пояснения вместо необработанного кода. | Простыми словами объяснить CI, r и RMSE. |
| Q&A Engagement & Communication Under Challenge | Вопросы и ответы RU/EN, признание ограничений. | Ответить прямо, не выдавать предположения за факты. |

## ABET PI 4.3: Justification of Professional Judgments
Каждый критерий — 25%.
| Критерий | Обоснование и границы |
|---|---|
| Baseline Selection & Problem Framing | Xie et al. (2023), Liu & Li (2024) обосновывают актуальность; синтетический сигнал не служит эмпирическим доказательством. Сравниваются mean-only, demographics-only, addiction-only и combined на одних фолдах. |
| Analysis of Methodological Trade-offs & Constraints | Среднее — самый простой benchmark (CV RMSE .674), addiction-only .581, demographics-only .669, combined .572. Усложнение даёт умеренный выигрыш, но не гарантирует внешнюю точность. Spearman для порядковых категорий, Welch для неравных групп, HC3 для гетероскедастичности. Bootstrap/Monte Carlo затратнее простых формул, но проверяют неопределённость и чувствительность; всё запускается на CPU без GPU и предобученных весов. |
| Risk Assessment & Scope Boundaries | Риск утечки между фолдами устранён группировкой идентичных паттернов. Дубли сохранены с sensitivity r=.506; overlap sensitivity r=.474; Cook's distance и нелинейность проверены. Категории не превращены в вымышленные часы, отсутствие платформы не имитируется. Пределы: неизвестный sampling frame, self-report, confounding, отсутствие внешней валидации. |
| Ethical Implications & Professional Responsibility | Вторичный анализ с атрибуцией, не свой опрос. Нет идентификации или контакта с участниками. Индивидуальные ответы и timestamps исключены из публичного архива; источник указан отдельно. Никаких причинных или диагностических выводов; этика первичного сбора и подлинность каждой анкеты независимо не подтверждены. |

## Рецензии P655
| Пункт | Результат проверки |
|---|---|
| R1 M1 | Локально: reproducible release, fixed environment, source checksum, expected numeric outputs, one-command run, logs. Открыто: публичная публикация и pinned commit. Анонимный архив не создавался: финал требует имена авторов; прежняя слепая рецензия уже завершена. |
| R1 M2 | Seed 42 сохранён; 2000 positive + 2000 null, обе exposure terms удалены в null, quantiles r/difference/group sizes и rejection rates. |
| R1 M3 | Survey SDs, 95% Fisher/Bootstrap r CI, Welch difference CI; оригинальные seed-42 CI и SD также указаны в статье и simulation/results. |
| R1 M4 | Pointwise pairs bootstrap band, 2000 resamples, fitted OLS, Spearman, quadratic term, Cook's distance, bounded score; marginal ≠ adjusted ≠ causal. |
| R1 M5 | Полные правила проверки, 0–8 часов только для синтетики, mapping 1=Yes/0=No, явная ошибка на missing/unknown values, duplicate test и sensitivity. |
| R1 m1 | Ссылки в порядке первого цитирования. |
| R1 m2 | LaTeX equations, индексы и нумерация. |
| R1 m3 | 4 страницы; 3 читаемые фигуры, подписи снизу; добавлены uncertainty и benchmark tables. На последней странице остаётся свободное место после References, без нарушения формата. |
| R1 m4 | Contributions в виде списка. |
| R2 Major 1 | Seed-specific imbalance и распределение heavy-group counts. |
| R2 Major 2 | Описательные средние отделены от одного Welch контраста; отдельный omnibus не заявлен. |
| R2 Major 3 | Генераторная зависимость и p-value относятся только к синтетическому benchmark. |
| R2 Minor 1 | Table I note: CI for group means, not differences. |
| R2 Minor 2 | Fig. 2: fitted least-squares line, pointwise participant-pair bootstrap; аналогичный synthetic plot отдельно. |
| R2 Minor 3 | DOI punctuation стандартизирована. |

## Данные и источники
- 571 строка × 81 столбец, 75 пунктов (10/19/16/30); 42 825 item responses. Нет пропусков в пунктах, один пропуск платформы, два повторных паттерна. Время заполнения в файле относится к 2025 году; 2026 — год публикации по индексу, не дата сбора.
- SHA-256 загруженного workbook и data/source.xlsx одинаков: b09c78d4d5b3d7408fa99418ab4b3d2d3664990b6c4ff9a7e23590194f690490.
- Независимый публичный индекс Item Response Warehouse подтверждает авторов, DOI, 571 участника, четыре шкалы и заявленную CC BY 4.0: https://itemresponsewarehouse.org/tables/torun_2026_academic_procrastination/ ; https://itemresponsewarehouse.org/tables/torun_2026_short_video_addiction/ ; https://itemresponsewarehouse.org/tables/torun_2026_ok/ ; https://itemresponsewarehouse.org/tables/torun_2026_bis11/ . Сам IRW предупреждает, что его codebook реконструирован и может содержать ошибки.
- DOI https://doi.org/10.5281/zenodo.24116589 и Zenodo record/API не удалось открыть при текущей независимой проверке. Поэтому сравнить байты с оригинальной публикацией и независимо подтвердить рекрутирование, этику и каждую анкету нельзя. Это ограничение отмечено в статье, README и защите. Не выдавать за собственный сбор.
- Проверены метаданные Xie DOI 10.3389/fpsyg.2023.1298361 и Liu/Li DOI 10.1057/s41599-024-03654-6. Ключ Çakıcı (7 положительных пунктов): https://toad.halileksi.net/olcek/akademik-erteleme-olcegi/ и дополнительное описание https://www.academia.edu/112561431/ . BIS-11 ключ: https://www.impulsivity.org/bis-11/bis-11-administration-and-scoring/ . Ключ self-control остаётся реконструированным по формулировкам, только exploratory. Перевод вопросов — рабочий английский gloss, не валидированная англоязычная анкета.

## Числовая сверка
| Метрика | Результат |
|---|---:|
| Pearson r, Fisher 95% CI | .508 [.444,.566] |
| Pearson p | 9.9671e-39 |
| Bootstrap r CI | [.452,.562] |
| Spearman addiction / duration | .518 / .212 |
| Alpha addiction / procrastination | .859 / .893 |
| Welch difference (189 vs 59) | .515 [.307,.723] |
| Welch t, df, p | 4.924; 87.79; 3.95065e-6 |
| Adjusted beta, R² | .490, .301 |
| Duplicate sensitivity / overlap sensitivity | .506 / .474 |
| CV RMSE mean / demographics / addiction / combined | .674 / .669 / .581 / .572 |
| Monte Carlo positive Pearson / Welch rejection | 99.95% / 98.85% |
| Monte Carlo null Pearson / Welch rejection | 6.35% / 5.45% |

## Исправления в этой версии
1. Добавлены четыре baseline модели и 5-fold CV; одинаковые паттерны остаются в одном фолде, предотвращая утечку.
2. Добавлена sensitivity без трёх пересекающихся по смыслу addiction items.
3. Восстановлены в статье CI и SD оригинальной симуляции, дополнены quantiles difference и правила валидации; корректнее описана Monte Carlo неопределённость.
4. Убрано ложное впечатление, что финальная версия уже опубликована; уточнён статус проверки DOI.
5. Fail-fast валидация вместо отключаемых assert в ключевых проверках анализа; one-command run, независимая числовая сверка, зафиксированные expected outputs, логи.
6. Синхронизированы статья, слайды, README, ответы рецензентам и текст защиты.

## GitHub
Репозиторий https://github.com/sultangaliimatai-create/task2-methodology-repo доступен на чтение и Public. Default branch main. В корне на момент проверки нет Final_Exam/. Попытка записи Git blob вернула HTTP 403 Resource not accessible by integration (аналогично прежней попытке записи). Никакие публичные файлы/коммиты не изменены. Для сдачи распаковать отдельно подготовленный GitHub upload ZIP, загрузить папку Final_Exam/ в существующий репозиторий, проверить публичную ссылку на README и записать фактический commit SHA. Не загружать локальный полный архив с данными. После установки зависимостей `python run_all.py` воспроизводит результаты; если источник недоступен, преподавателю можно дать локальный комплект. Перед защитой открыть DOI в браузере, проверить лицензию и по возможности сверить SHA-256 повторно скачанного оригинала.

## Финальный фактический прогон
В отдельной папке удалены вычисляемые CSV, JSON, графики и каталоги simulation/results. Первоначальный запуск выявил ошибку создания родительской папки simulation; исправлено `mkdir(parents=True, exist_ok=True)`. Повторный `python run_all.py` завершён успешно за 17.17 с в имеющемся окружении Python 3.13.5 с версиями из requirements.txt (новый virtualenv с повторной сетевой установкой пакетов не проверялся). Все 8 unit tests и независимая проверка прошли; сверены все 42 825 числовых кодировок, composite scores, Pearson, Alpha, Welch, групповые таблицы, Monte Carlo, folds, workbook hash и ключевые значения в LaTeX. Логи: results/run_log.txt, simulation_run_log.txt, test_log.txt, verification_log.txt. Визуально проверены 4 страницы PDF и 4 слайда; сборка LaTeX не показала overfull boxes или unresolved references. Фактический тайминг выступления остаётся проверить вручную.
