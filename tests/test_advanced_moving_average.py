import pytest

from testing_examples.advanced import moving_average

"""
    moving_average(values: list[float], window: int) -> list [float]

    Äquivalenzklassen:
        Err     window < 1, len(values) > window    Repräsentant -1
        Rest    values
"""