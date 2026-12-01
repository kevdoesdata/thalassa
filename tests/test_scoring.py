"""Tests for thalassa.scoring.

Kept intentionally simple: these exist so the honest-scoring math
can't silently rot while the rest of the project grows.
"""

from __future__ import annotations

import pandas as pd

from thalassa.scoring import mean_absolute_error, residual, root_mean_squared_error


def test_residual_is_zero_for_identical_series() -> None:
    s = pd.Series([1.0, 2.0, 3.0])
    assert (residual(s, s) == 0).all()


def test_mean_absolute_error_matches_hand_calculation() -> None:
    observed = pd.Series([1.0, 2.0, 3.0])
    predicted = pd.Series([1.5, 2.0, 2.0])
    # |1-1.5| + |2-2| + |3-2| = 0.5 + 0 + 1 = 1.5 -> mean 0.5
    assert mean_absolute_error(observed, predicted) == 0.5


def test_root_mean_squared_error_matches_hand_calculation() -> None:
    observed = pd.Series([0.0, 0.0])
    predicted = pd.Series([3.0, 4.0])
    # sqrt(mean(9, 16)) = sqrt(12.5)
    assert round(root_mean_squared_error(observed, predicted), 4) == round(12.5**0.5, 4)
