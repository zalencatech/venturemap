"""The single Pipeline (preprocessing + model) and the settings we search over."""

from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline

from src import config
from src.features import build_preprocessor


def build_pipeline():
    """
    One Pipeline object: preprocessing followed by a model.
    The "model" step is only a placeholder; the grid search below replaces it with
    each candidate model in turn.
    """
    return Pipeline([
        ("preprocess", build_preprocessor()),
        ("model", Ridge()),
    ])


def build_param_grid():
    """
    Candidates for the cross-validated search. Each dictionary is one model family;
    keys starting with "model__" are that model's hyperparameters.
    """
    seed = config.RANDOM_STATE
    return [
        {
            "model": [Ridge()],
            "model__alpha": [0.01, 0.1, 1, 10, 100],
        },
        {
            "model": [RandomForestRegressor(random_state=seed)],
            "model__n_estimators": [100, 300],
            "model__max_depth": [3, 5, None],
            "model__min_samples_leaf": [1, 3, 5],
        },
        {
            "model": [GradientBoostingRegressor(random_state=seed)],
            "model__n_estimators": [100, 200],
            "model__learning_rate": [0.05, 0.1],
            "model__max_depth": [2, 3],
        },
    ]
