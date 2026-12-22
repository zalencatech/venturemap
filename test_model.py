from src import config
from src.model import build_param_grid, build_pipeline
from tests.helpers import make_synthetic_dataset


def test_pipeline_has_preprocessing_and_model_steps():
    pipeline = build_pipeline()
    assert [name for name, _ in pipeline.steps] == ["preprocess", "model"]


def test_pipeline_fits_and_predicts_with_missing_values():
    df = make_synthetic_dataset().dropna(subset=[config.TARGET])
    pipeline = build_pipeline().fit(df[config.FEATURES], df[config.TARGET])
    predictions = pipeline.predict(df[config.FEATURES])
    assert len(predictions) == len(df)


def test_param_grid_covers_three_model_families():
    families = {type(grid["model"][0]).__name__ for grid in build_param_grid()}
    assert families == {"Ridge", "RandomForestRegressor", "GradientBoostingRegressor"}
