import pandas as pd

from src.cleaning import clean_data


def test_clean_data():
    data = pd.DataFrame({
        "icao24": ["abc123", "abc123", "def456"],
        "time_position": [100, 100, 200],
        "longitude": [26.0, 26.0, None],
        "latitude": [44.0, 44.0, 45.0],
        "callsign": [" test1 ", " test1 ", "test2"]
    })

    cleaned = clean_data(data)

    assert cleaned.shape[0] == 1
    assert cleaned.iloc[0]["callsign"] == "TEST1"