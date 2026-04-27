"""Общие утилиты для курсовой работы. Предобработка данных и загрузка."""
import numpy as np
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).parent / 'data'
RANDOM_STATE = 42

# Целевые переменные
TARGET_IC50 = 'IC50, mM'
TARGET_CC50 = 'CC50, mM'
TARGET_SI = 'SI'
TARGETS = [TARGET_IC50, TARGET_CC50, TARGET_SI]

# Константные столбцы (1 уникальное значение) — удаляем
CONST_COLS = [
    'NumRadicalElectrons', 'SMR_VSA8', 'SlogP_VSA9', 'fr_N_O', 'fr_SH',
    'fr_azide', 'fr_barbitur', 'fr_benzodiazepine', 'fr_diazo',
    'fr_dihydropyridine', 'fr_isocyan', 'fr_isothiocyan', 'fr_lactam',
    'fr_nitroso', 'fr_phos_acid', 'fr_phos_ester', 'fr_prisulfonamd', 'fr_thiocyan',
]

# Столбцы с NaN (3 пропуска) — заполняем медианой
NA_COLS = [
    'MaxPartialCharge', 'MinPartialCharge', 'MaxAbsPartialCharge',
    'MinAbsPartialCharge', 'BCUT2D_MWHI', 'BCUT2D_MWLOW', 'BCUT2D_CHGHI',
    'BCUT2D_CHGLO', 'BCUT2D_LOGPHI', 'BCUT2D_LOGPLOW', 'BCUT2D_MRHI', 'BCUT2D_MRLOW',
]


def load_data():
    """Загружает и предобрабатывает данные."""
    df = pd.read_csv(DATA_DIR / 'compounds.csv')

    # Удаляем индексный столбец и константные
    drop_cols = ['Unnamed: 0'] + CONST_COLS
    df = df.drop(columns=[c for c in drop_cols if c in df.columns], errors='ignore')

    # Заполняем пропуски медианой
    for col in NA_COLS:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())

    return df


def get_features_and_target(df, target_col):
    """Возвращает X (признаки) и y (целевая переменная)."""
    feature_cols = [c for c in df.columns if c not in TARGETS]
    X = df[feature_cols].copy()
    y = df[target_col].copy()
    return X, y


def get_classification_target(df, target_col, threshold=None):
    """Создаёт бинарную целевую: 1 если значение > threshold (или > median)."""
    if threshold is None:
        threshold = df[target_col].median()
    y = (df[target_col] > threshold).astype(int)
    return y, threshold
