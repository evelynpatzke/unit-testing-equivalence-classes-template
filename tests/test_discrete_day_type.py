from testing_examples.discrete import day_type

"""
day_type(day: str) -> str:

Äquivalenzklassen:
    WD      day = {"monday", "tuesday", "wednesday",
            "thursday","friday"}                      Repräsentant monday     erwartet "weekday"
    WE      day = {"saturday, sunday"}                Repräsentant saturday   erwartet "weekend"
    Inv     day != {WD, WE}                           Repräsentant montag     erwartet "invalid"

Grenzen:
    keine; entweder die Werte liegen in einer der Klassen oder nicht.
"""


def test_day_type_return_weekday_for_monday():
    assert day_type("monday") == "weekday"


def test_day_type_return_weekday_for_tuesday():
    assert day_type("tuesday") == "weekday"


def test_day_type_return_weekday_for_wednesday():
    assert day_type("wednesday") == "weekday"


def test_day_type_return_weekday_for_thursday():
    assert day_type("thursday") == "weekday"


def test_day_type_return_weekday_for_friday():
    assert day_type("friday") == "weekday"


def test_day_type_return_weekend_for_saturday():
    assert day_type("saturday") == "weekend"


def test_day_type_return_weekend_for_sunday():
    assert day_type("sunday") == "weekend"


def test_day_type_return_invalid_for_something_else():
    assert day_type("montag") == "invalid"
    assert day_type("banana") == "invalid"
    assert day_type("sunda") == "invalid"
