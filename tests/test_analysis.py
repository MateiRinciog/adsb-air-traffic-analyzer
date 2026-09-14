import pandas as pd

from src.analysis import aircraft_state


def test_ground():
    row = pd.Series({"on_ground": True, "vertical_rate": 0})
    assert aircraft_state(row) == "GROUND"


def test_climb():
    row = pd.Series({"on_ground": False, "vertical_rate": 4})
    assert aircraft_state(row) == "CLIMB"


def test_descent():
    row = pd.Series({"on_ground": False, "vertical_rate": -4})
    assert aircraft_state(row) == "DESCENT"


def test_level():
    row = pd.Series({"on_ground": False, "vertical_rate": 0.2})
    assert aircraft_state(row) == "LEVEL"


def test_unknown():
    row = pd.Series({"on_ground": False, "vertical_rate": float("nan")})
    assert aircraft_state(row) == "UNKNOWN"