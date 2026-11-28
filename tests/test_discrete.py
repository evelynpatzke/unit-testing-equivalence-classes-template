import math
import sys

import pytest

from testing_examples.discrete import calculate_grade
from testing_examples.discrete import classify_temperature
from testing_examples.discrete import day_type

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
    um 100  100.0 - 1e-6, 100.0, 100.0 + 1e-6
    um 90   90.0 - 1e-6, 90.0, 90.0 + 1e-6
    um 0    -1e-6, 0.0 und -0.0, 1e-6
"""
