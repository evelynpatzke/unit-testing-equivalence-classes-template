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
    H       30.0 <  temp            Repräsentant 35    erwartet "hot"
    Err     nan                     Repräsentant nan   erwartet ValueError

Grenzen:
EPS = 1e-6
    um 0    (0.0 - EPS),     0.0, -0.0,     (0.0 + EPS)
    um 10   (10.0 - EPS),    10.0,          (90.0 + EPS)
    um 20   (20.0 - EPS),    20.0,          (80.0 + EPS)
    um 30   (30.0 - EPS),    30.0,          (70.0 + EPS)
"""