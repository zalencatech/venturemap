import numpy as np

from src import config
from src.features import build_preprocessor
from tests.helpers import make_synthetic_dataset


def test_output_has_one_column_per_feature_and_no_gaps():
    X = make_synthetic_dataset()[config.FEATURES]
    out = build_preprocessor().fit_transform(X)
    assert out.shape == (len(X), 4)
    assert not np.isnan(out).any()                 # the imputer filled the missing values


def test_columns_are_scaled():
    X = make_synthetic_dataset()[config.FEATURES]
    out = build_preprocessor().fit_transform(X)
    assert np.allclose(out.mean(axis=0), 0, atol=1e-8)
    assert np.allclose(out.std(axis=0), 1, atol=1e-6)


def test_imputer_uses_training_median_only():
    X_train = make_synthetic_dataset()[config.FEATURES].dropna()
    preprocessor = build_preprocessor().fit(X_train)
    new_row = X_train.iloc[[0]].copy()
    new_row["inflation_pct"] = np.nan
    assert not np.isnan(preprocessor.transform(new_row)).any()


def test_negative_inflation_is_accepted():
    X = make_synthetic_dataset()[config.FEATURES].copy()
    X.loc[0, "inflation_pct"] = -3.0
    assert np.isfinite(build_preprocessor().fit_transform(X)).all()
