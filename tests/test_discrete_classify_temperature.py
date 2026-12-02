import math

import pytest

from testing_examples.discrete import classify_temperature

"""
classify_temperature(temp_celsius: float) -> str:

Äquivalenzklassen:
temp = temp_celsius
    F       temp < 0.0              Repräsentant -1    erwartet "freezing"
    C       0.0 <= temp < 10.0      Repräsentant 5     erwartet "cold"
    M       10.0 <= temp < 20.0     Repräsentant 15    erwartet "mild"
    W       20.0 <= temp < 30.0     Repräsentant 25    erwartet "warm"
    H       30.0 <=  temp            Repräsentant 35    erwartet "hot"
    Err     nan                     Repräsentant nan   erwartet ValueError

Grenzen:
EPS = 1e-6
    um 0    (0.0 - EPS),     0.0, -0.0,     (0.0 + EPS)
    um 10   (10.0 - EPS),    10.0,          (90.0 + EPS)
    um 20   (20.0 - EPS),    20.0,          (80.0 + EPS)
    um 30   (30.0 - EPS),    30.0,          (70.0 + EPS)
"""

EPS = 1e-6  # = 0.000001


def test_classify_temperature_returns_freezing_on_representative():
    assert classify_temperature(-1.0) == "freezing"


def test_classify_temperature_returns_freezing_below_0():
    assert classify_temperature(0.0 - EPS) == "freezing"
    assert classify_temperature(-0.0 - EPS) == "freezing"


def test_classify_temperature_returns_cold_on_and_above_0():
    assert classify_temperature(0.0) == "cold"
    assert classify_temperature(-0.0) == "cold"
    assert classify_temperature(0.0 + EPS) == "cold"
    assert classify_temperature(-0.0 + EPS) == "cold"


def test_classify_temperature_returns_cold_on_representative():
    assert classify_temperature(5.0) == "cold"


def test_classify_temperature_returns_cold_below_10():
    assert classify_temperature(10.0 - EPS) == "cold"


def test_classify_temperature_returns_mild_on_and_above_10():
    assert classify_temperature(10.0) == "mild"
    assert classify_temperature(10.0 + EPS) == "mild"


def test_classify_temperature_returns_mild_on_representative():
    assert classify_temperature(15.0) == "mild"


def test_classify_temperature_returns_mild_below_20():
    assert classify_temperature(20.0 - EPS) == "mild"


def test_classify_temperature_returns_warm_on_and_above_20():
    assert classify_temperature(20.0) == "warm"
    assert classify_temperature(20.0 + EPS) == "warm"


def test_classify_temperature_returns_warm_on_representative():
    assert classify_temperature(25.0) == "warm"


def test_classify_temperature_returns_warm_below_30():
    assert classify_temperature(30.0 - EPS) == "warm"


def test_classify_temperature_returns_hot_on_and_above_30():
    assert classify_temperature(30.0) == "hot"
    assert classify_temperature(30.0 + EPS) == "hot"


def test_classify_temperature_returns_hot_on_representative():
    assert classify_temperature(35.0) == "hot"


def test_classify_temperature_returns_not_hot_below_30():
    assert classify_temperature(30.0 - EPS) != "hot"


def test_classify_temperature_raises_error_if_nan():
    with pytest.raises(ValueError):
        classify_temperature(math.nan)


def test_classify_temperature_returns_hot_for_plus_inf():
    assert classify_temperature(math.inf)


def test_classify_temperature_returns_freezing_for_minus_inf():
    assert classify_temperature(-math.inf)
