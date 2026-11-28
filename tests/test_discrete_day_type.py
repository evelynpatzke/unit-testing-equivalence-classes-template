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

