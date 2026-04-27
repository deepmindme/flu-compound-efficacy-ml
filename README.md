# Прогнозирование эффективности соединений против вируса гриппа

Курсовая работа по дисциплине «Классическое машинное обучение» (НИЯУ МИФИ).

## Задача

На основе 1001 химического соединения с известными показателями эффективности против вируса гриппа построить модели для прогнозирования:

- **IC50** — концентрация, при которой подавляется 50% вируса (чем ниже, тем лучше)
- **CC50** — цитотоксическая концентрация (чем выше, тем безопаснее)
- **SI = CC50 / IC50** — индекс селективности (чем выше, тем перспективнее соединение)

## Решённые задачи

| # | Задача | Тип | Лучшая модель | Результат |
|---|--------|-----|---------------|-----------|
| 1 | Регрессия IC50 | Регрессия | RandomForest | R² = 0.43 |
| 2 | Регрессия CC50 | Регрессия | RandomForest | R² = 0.53 |
| 3 | Регрессия SI | Регрессия | RandomForest | R² ≈ 0.35 |
| 4 | IC50 > медианы | Классификация | GradientBoosting | AUC = 0.80 |
| 5 | CC50 > медианы | Классификация | RandomForest | AUC = 0.85 |
| 6 | SI > медианы | Классификация | RandomForest | AUC = 0.73 |
| 7 | SI > 8 | Классификация | HistGradientBoosting | F1 = 0.59 |

## Структура репозитория

```
├── 01_eda.ipynb                      # Разведочный анализ данных
├── 02_regression_ic50.ipynb          # Регрессия IC50
├── 03_regression_cc50.ipynb          # Регрессия CC50
├── 04_regression_si.ipynb            # Регрессия SI
├── 05_classification_ic50.ipynb      # Классификация IC50 > median
├── 06_classification_cc50.ipynb      # Классификация CC50 > median
├── 07_classification_si_median.ipynb # Классификация SI > median
├── 08_classification_si_8.ipynb      # Классификация SI > 8
├── utils.py                          # Общие функции загрузки и предобработки
├── data/
│   └── compounds.csv                 # Датасет (1001 соединение, 210 дескрипторов)
└── output/
    └── *.png                         # Графики из ноутбуков
```

## Используемые модели

- Ridge / Lasso
- RandomForestRegressor / Classifier
- GradientBoostingRegressor / Classifier
- HistGradientBoostingRegressor / Classifier
- LogisticRegression, SVC

Для каждой задачи: кросс-валидация (5-fold), GridSearchCV для двух лучших моделей, анализ важности признаков.

## Запуск

```bash
pip install pandas numpy scikit-learn matplotlib seaborn openpyxl
jupyter notebook
```

Ноутбуки выполняются независимо друг от друга. Данные загружаются из `data/compounds.csv`.
