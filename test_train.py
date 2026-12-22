from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold

from src import config
from src.data import drop_missing_target, features_and_target
from src.model import build_pipeline
from src.train import best_per_family, count_fits, run_search, search_table
from tests.helpers import make_synthetic_dataset

SMALL_GRID = [
    {"model": [Ridge()], "model__alpha": [0.1, 1.0, 10.0]},
    {"model": [RandomForestRegressor(n_estimators=15, random_state=0)], "model__max_depth": [2, 4]},
]


def run_small_search():
    df, _ = drop_missing_target(make_synthetic_dataset())
    X, y = features_and_target(df)
    return run_search(build_pipeline(), SMALL_GRID, X, y, df[config.GROUP_COLUMN], folds=3)


def test_search_uses_grouped_cross_validation():
    search = run_small_search()
    assert isinstance(search.cv, GroupKFold)
    assert search.best_estimator_ is not None


def test_search_table_is_sorted_best_first():
    rows = search_table(run_small_search())
    assert len(rows) == 5
    assert [row["rank"] for row in rows] == sorted(row["rank"] for row in rows)
    assert rows[0]["cv_mae"] == min(row["cv_mae"] for row in rows)


def test_best_per_family_has_one_row_per_model():
    rows = search_table(run_small_search())
    assert {row["model"] for row in best_per_family(rows)} == {"Ridge", "RandomForestRegressor"}


def test_count_fits_is_candidates_times_folds():
    assert count_fits(run_small_search(), folds=3) == 15
