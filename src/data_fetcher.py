import requests
import pandas as pd

URL = "https://opensky-network.org/api/states/all"

PARAMS = {
    "lamin": 40.0,
    "lomin": 20.0,
    "lamax": 50.0,
    "lomax": 30.0
}

COLUMNS = [
    "icao24",
    "callsign",
    "origin_country",
    "time_position",
    "last_contact",
    "longitude",
    "latitude",
    "baro_altitude",
    "on_ground",
    "velocity",
    "true_track",
    "vertical_rate",
    "sensors",
    "geo_altitude",
    "squawk",
    "spi",
    "position_source"
]


def fetch_aircraft_data():
    response = requests.get(URL, params=PARAMS, timeout=30)
    response.raise_for_status()

    data = response.json()

    if data["states"] is None:
        return pd.DataFrame(columns=COLUMNS + ["snapshot_time"])

    flight_data = pd.DataFrame(data["states"], columns=COLUMNS)
    flight_data["snapshot_time"] = data["time"]

    return flight_data