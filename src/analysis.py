import pandas as pd
from src.calculations import haversine_distance

def aircraft_state(row):
    vertical_rate = row["vertical_rate"]
    on_ground = row["on_ground"]
    
    if on_ground:
        return "GROUND"
    
    if pd.isna(vertical_rate):
        return "UNKNOWN"
        
    if vertical_rate > 0.5:
        return "CLIMB"
    
    if vertical_rate < -0.5:
        return "DESCENT"
    
    return "LEVEL"

def analyze_air_traffic(flight_data):
    
    analysis_data = flight_data.copy()
    analysis_data["flight_state"] = analysis_data.apply(aircraft_state, axis=1)

    return analysis_data


def build_trajectory_data(flight_data):
    
    trajectory_data = flight_data.sort_values(["icao24", "time_position"]).copy()

    trajectory_data["previous_latitude"] = trajectory_data.groupby("icao24")["latitude"].shift(1)
    trajectory_data["previous_longitude"] = trajectory_data.groupby("icao24")["longitude"].shift(1)
    trajectory_data["previous_time"] = trajectory_data.groupby("icao24")["time_position"].shift(1)
    trajectory_data["previous_altitude"] = trajectory_data.groupby("icao24")["baro_altitude"].shift(1)

    trajectory_data["delta_time_s"] = trajectory_data["time_position"] - trajectory_data["previous_time"]

    trajectory_data["distance_km"] = haversine_distance(
        trajectory_data["previous_latitude"],
        trajectory_data["previous_longitude"],
        trajectory_data["latitude"],
        trajectory_data["longitude"]
    )

    trajectory_data["calculated_velocity_m_s"] = (trajectory_data["distance_km"] * 1000 / trajectory_data["delta_time_s"])

    trajectory_data["calculated_vertical_rate_m_s"] = (trajectory_data["baro_altitude"] - trajectory_data["previous_altitude"]) / trajectory_data["delta_time_s"]

    trajectory_data.loc[trajectory_data["delta_time_s"] <= 0,["calculated_velocity_m_s", "calculated_vertical_rate_m_s"]] = float("nan")

    return trajectory_data


def build_aircraft_summary(trajectory_data):
    summary_df = trajectory_data.groupby("icao24").agg(
        callsign=("callsign", "first"),
        origin_country=("origin_country", "first"),
        observations=("icao24", "size"),
        first_time=("time_position", "min"),
        last_time=("time_position", "max"),
        total_distance_km=("distance_km", "sum"),
        average_velocity_m_s=("velocity", "mean"),
        max_velocity_m_s=("velocity", "max"),
        average_calculated_velocity_m_s=("calculated_velocity_m_s", "mean"),
        average_altitude_m=("baro_altitude", "mean"),
        max_altitude_m=("baro_altitude", "max")
    ).reset_index()

    summary_df["duration_s"] = summary_df["last_time"] - summary_df["first_time"]

    return summary_df


def generate_traffic_summary(analysis_data):
    total_aircraft = analysis_data["icao24"].nunique()
    airborne_count = analysis_data.loc[analysis_data["on_ground"] == False, "icao24"].nunique()
    on_ground_count = analysis_data.loc[analysis_data["on_ground"] == True, "icao24"].nunique()

    flight_states = analysis_data["flight_state"].value_counts()
    top_countries = analysis_data["origin_country"].value_counts().head(5)

    print("\nAIR TRAFFIC SUMMARY")
    print("-" * 40)
    print(f"Unique aircraft: {total_aircraft}")
    print(f"Aircraft airborne: {airborne_count}")
    print(f"Aircraft on ground: {on_ground_count}")

    print("\nFLIGHT STATES")
    print("-" * 40)
    print(flight_states)

    print("\nTOP 5 ORIGIN COUNTRIES")
    print("-" * 40)
    print(top_countries)  
    
    