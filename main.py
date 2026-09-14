from src.collector import collect_snapshots
from src.cleaning import clean_data
from src.validation import validation
from src.analysis import analyze_air_traffic, build_trajectory_data, build_aircraft_summary, generate_traffic_summary
from src.visualization import plot_trajectories, plot_altitude_profile, plot_velocity_comparison


def main():
    print("Collecting ADS-B data...")

    raw_data = collect_snapshots()

    cleaned_data = clean_data(raw_data)

    validation(cleaned_data)

    analysis_data = analyze_air_traffic(cleaned_data)

    generate_traffic_summary(analysis_data)

    trajectory_data = build_trajectory_data(analysis_data)

    summary_df = build_aircraft_summary(trajectory_data)

    trajectory_data.to_csv("data/trajectory_data.csv", index=False)
    summary_df.to_csv("data/aircraft_summary.csv", index=False)

    print("\nTRAJECTORY SUMMARY")
    print("-" * 40)
    print(summary_df.sort_values("total_distance_km", ascending=False).head(10))

    plot_trajectories(trajectory_data)

    aircraft_counts = trajectory_data["icao24"].value_counts()
    selected_aircraft = aircraft_counts.index[0]

    plot_altitude_profile(trajectory_data, selected_aircraft)
    plot_velocity_comparison(trajectory_data, selected_aircraft)


if __name__ == "__main__":
    main()
