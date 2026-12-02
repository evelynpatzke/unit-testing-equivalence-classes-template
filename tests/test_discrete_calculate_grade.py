import pytest

from testing_examples.discrete import calculate_grade

"""
calculate_grade(score: float) -> str:

Äquivalenzklassen:
    A       90.0 <= score <= 100.0      Repräsentant 95    erwartet "A"
    B       80.0 <= score < 90.0        Repräsentant 85    erwartet "B"
    C       70.0 <= score < 80.0        Repräsentant 75    erwartet "C"
    D       60.0 <= score < 70.0        Repräsentant 65    erwartet "D"
    F        0.0 <= score < 60.0        Repräsentant 5     erwartet "F"
    Err     score < 0.0, score > 100.0  Repräsentant 200   erwartet ValueError

Grenzen:
EPS = 1e-6
    um 100  (100.0 - EPS),     100.0,          (100.0 + EPS)
    um 90   (90.0 - EPS),      90.0,           (90.0 + EPS)
    um 80   (80.0 - EPS),      80.0,           (80.0 + EPS)
    um 70   (70.0 - EPS),      70.0,           (70.0 + EPS)
    um 60   (60.0 - EPS),      60.0,           (60.0 + EPS)
    um 0    -EPS,              0.0 und -0.0,   EPS
"""

EPS = 1e-6  # = 0.000001


# Klasse E Tests (ohne Boundaries):
def test_calculate_grade_returns_error_on_lesser_zero_and_greater_100():
    # Kleiner 0
    with pytest.raises(ValueError):
        calculate_grade(-1.0)
    # Größer 100
    with pytest.raises(ValueError):
        calculate_grade(200.0)


# Klasse A Tests:
@pytest.mark.parametrize(
    "score, expected",
    [
        (100.0, "A"),
        (100.0 - EPS, "A"),
        (90.0 + EPS, "A"),
        (90.0, "A"),
    ],
)
# In A:
def test_calculate_grade_returns_a_on_boundaries(score, expected):
    assert calculate_grade(score) == expected


def test_calculate_grade_returns_a_on_representative():
    assert calculate_grade(95.0) == "A"


# Nicht in A:
def test_calculate_grade_returns_not_a_below_90():
    assert calculate_grade(90.0 - EPS) != "A"


def test_calculate_grade_raises_error_above_100():
    with pytest.raises(ValueError):
        calculate_grade(100.0 + EPS)


# Klasse B Tests:
@pytest.mark.parametrize(
    "score, expected",
    [
        (90.0 - EPS, "B"),
        (80.0 + EPS, "B"),
        (80.0, "B"),
    ],
)
def test_calculate_grade_returns_b_on_boundaries(score, expected):
    assert calculate_grade(score) == expected


# In B:
def test_calculate_grade_returns_b_on_representative():
    assert calculate_grade(85.0) == "B"


# Nicht in B:
def test_calculate_grade_returns_not_b_on_and_above_90():
    assert calculate_grade(90.0) != "B"
    assert calculate_grade(90.0 + EPS) != "B"


def test_calculate_grade_returns_not_b_below_80():
    assert calculate_grade(80.0 - EPS) != "B"


# Klasse C Tests:
@pytest.mark.parametrize(
    "score, expected",
    [
        (80.0 - EPS, "C"),
        (70.0 + EPS, "C"),
        (70.0, "C"),
    ],
)
# In C:
def test_calculate_grade_returns_c_on_boundaries(score, expected):
    assert calculate_grade(score) == expected


def test_calculate_grade_returns_c_on_representative():
    assert calculate_grade(75.0) == "C"


# Nicht in C:
def test_calculate_grade_returns_not_c_on_and_above_80():
    assert calculate_grade(80.0) != "C"
    assert calculate_grade(80.0 + EPS) != "C"


def test_calculate_grade_returns_not_c_below_70():
    assert calculate_grade(70 - EPS) != "C"


# Klasse D Tests:
@pytest.mark.parametrize(
    "score, expected",
    [
        (70.0 - EPS, "D"),
        (60.0 + EPS, "D"),
        (60.0, "D"),
    ],
)
# In D:
def test_calculate_grade_returns_d_on_boundaries(score, expected):
    assert calculate_grade(score) == expected


def test_calculate_grade_returns_d_on_representative():
    assert calculate_grade(65.0) == "D"


# Nicht in D:
def test_calculate_grade_returns_not_d_on_and_above_70():
    assert calculate_grade(70.0) != "D"
    assert calculate_grade(70.0 + EPS) != "D"


def test_calculate_grade_returns_not_d_below_60():
    assert calculate_grade(60.0 - EPS) != "D"


# Klasse F Tests:
@pytest.mark.parametrize(
    "score, expected",
    [
        (60.0 - EPS, "F"),
        (0.0 + EPS, "F"),
        (0.0, "F"),
        (-0.0, "F")
    ]
)
# In F:
def test_calculate_grade_returns_f_on_boundaries(score, expected):
    assert calculate_grade(score) == expected


def test_calculate_grade_returns_f_on_representative():
    assert calculate_grade(5.0) == "F"


# Nicht in F:
def test_calculate_grade_returns_not_f_on_and_above_60():
    assert calculate_grade(60.0) != "F"
    assert calculate_grade(60.0 + EPS) != "F"


def test_calculate_grade_raises_error_below_0():
    with pytest.raises(ValueError):
        calculate_grade(0.0 - EPS)
    with pytest.raises(ValueError):
        calculate_grade(-0.0 - EPS)
