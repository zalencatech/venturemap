"""Preprocessing: the first half of the Pipeline."""

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler


def _number_steps(reshape=None):
    """
    Steps for one group of numeric columns:
      1. fill missing values with the median of the training data
      2. optionally reshape a skewed column (log-like transform)
      3. scale to mean 0 and standard deviation 1
    """
    steps = [("impute", SimpleImputer(strategy="median"))]
    if reshape is not None:
        steps.append(("reshape", FunctionTransformer(reshape, feature_names_out="one-to-one")))
    steps.append(("scale", StandardScaler()))
    return Pipeline(steps)


def build_preprocessor():
    """
    Each column gets the treatment that suits it:
      * GDP per capita ranges from hundreds to nearly 100,000 dollars -> log1p
      * inflation has a few extreme values (one is above 200 %) and can be negative
        -> arcsinh behaves like a log for large values but also accepts negatives
      * growth and year are already on a reasonable scale
    Only numpy functions are used, so a saved model does not depend on our own code.
    """
    return ColumnTransformer([
        ("gdp_per_capita", _number_steps(np.log1p), ["gdp_per_capita_usd"]),
        ("inflation", _number_steps(np.arcsinh), ["inflation_pct"]),
        ("growth_and_year", _number_steps(), ["gdp_growth_pct", "year"]),
    ])
