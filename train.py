"""Hyperparameter search with cross-validation (training countries only)."""

from sklearn.model_selection import GridSearchCV, GroupKFold

from src import config

# Mean absolute error is the main score (it is in percentage points, easy to read);
# R squared is recorded as well. The best candidate is chosen by MAE.
SCORING = {"mae": "neg_mean_absolute_error", "r2": "r2"}


def run_search(pipeline, param_grid, X_train, y_train, groups_train, folds=None):
    """
    Try every candidate in the grid with grouped cross-validation.

    GroupKFold keeps all rows of a country in the same fold, so each validation fold
    consists of countries the model has not seen, just like the final test.
    After the search, the best candidate is refitted on the whole training set.
    """
    folds = folds or config.CV_FOLDS
    search = GridSearchCV(
        estimator=pipeline,
        param_grid=param_grid,
        scoring=SCORING,
        refit="mae",
        cv=GroupKFold(n_splits=folds),
    )
    search.fit(X_train, y_train, groups=groups_train)
    return search


def _clean_params(params):
    """Drop the model object and the 'model__' prefix, keeping just the settings."""
    return {key.replace("model__", ""): value for key, value in params.items() if key != "model"}


def search_table(search):
    """Turn cv_results_ into a list of rows, best candidate first."""
    results = search.cv_results_
    rows = []
    for i, params in enumerate(results["params"]):
        rows.append({
            "model": type(params["model"]).__name__,
            "params": _clean_params(params),
            "cv_mae": float(-results["mean_test_mae"][i]),
            "cv_mae_std": float(results["std_test_mae"][i]),
            "cv_r2": float(results["mean_test_r2"][i]),
            "rank": int(results["rank_test_mae"][i]),
        })
    return sorted(rows, key=lambda row: row["rank"])


def best_per_family(rows):
    """The best candidate of each model family (rows must be sorted best first)."""
    best = {}
    for row in rows:
        best.setdefault(row["model"], row)
    return list(best.values())


def count_fits(search, folds=None):
    folds = folds or config.CV_FOLDS
    return len(search.cv_results_["params"]) * folds
