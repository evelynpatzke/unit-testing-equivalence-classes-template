"""
find_max(arr: list[float]) -> float | None

Äquivalenzklassen:
    NaN     NaN in der Liste    Repräsentant NaN                erwartet Exception
    None    leere Liste         Repräsentant None               erwartet None
    Rest    Nicht leere Liste   Repräsentant [-1.1, 0, 1.1]     erwartet 1.1
            ohne NaN

Besondere Fälle:
    NaN in der Liste
    leere Liste
    + oder - Unendlich in der Liste
    + Unendlich verglichen mit größtem endlichen Float
    Kleinster Abstand zwischen Floats
"""

import math
import sys

import pytest

from testing_examples.advanced import find_max

NAN = math.nan
INF = math.inf
EPS = sys.float_info.epsilon
MAX_FLOAT = sys.float_info.max


@pytest.mark.parametrize(
    "input, expected",
    [
        ([NAN, 1.0, 2.0], 2.0),
        ([1.0, NAN, 2.0], 2.0),
        ([1.0, 2.0, NAN], 2.0)
    ]
)
def test_find_max_returns_max_val_when_nan_in_list(input, expected):
    # '>' mit NaN liefert immer false!
    assert find_max(input) == expected


def test_find_max_returns_nan_when_nan_only_element():
    # '==' mit NaN liefert immer false!
    assert math.isnan(find_max([NAN]))


def test_find_max_returns_none_for_empty_list():
    assert find_max([]) is None


@pytest.mark.parametrize(
    "input, expected",
    [
        ([INF, 1.0, 2.0], INF),
        ([1.0, INF, 2.0], INF),
        ([1.0, 2.0, INF], INF)
    ]
)
def test_find_max_returns_inf_when_inf_in_list(input, expected):
    assert find_max(input) == expected


@pytest.mark.parametrize(
    "input, expected",
    [
        ([-INF, 1.0, 2.0], 2.0),
        ([1.0, -INF, 2.0], 2.0),
        ([1.0, 2.0, -INF], 2.0)
    ]
)
def test_find_max_returns_2_when_minus_inf_in_list(input, expected):
    assert find_max(input) == expected


@pytest.mark.parametrize(
    "input, expected",
    [
        ([1.0, 1.0 + EPS], 1.0 + EPS),
        ([1.0 + EPS, 1.0], 1.0 + EPS),
        ([1.0, 1.0 - EPS], 1.0),
        ([1.0 - EPS, 1.0], 1.0)
    ]
)
def test_find_max_with_epsilon_around_one(input, expected):
    assert find_max(input) == expected


@pytest.mark.parametrize(
    "input, expected",
    [
        ([INF, 1.0, MAX_FLOAT], INF),
        ([MAX_FLOAT, 1.0, INF], INF),
    ],
)
def test_find_max_returns_inf_with_max_float_and_inf(input, expected):
    assert find_max(input) == expected
