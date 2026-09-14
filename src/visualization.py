import matplotlib.pyplot as plt


def plot_trajectories(trajectory_data, top_n=5):
    aircraft_counts = trajectory_data["icao24"].value_counts().head(top_n)
    selected_aircraft = aircraft_counts.index

    plt.figure()

    for icao24 in selected_aircraft:
        aircraft = trajectory_data[trajectory_data["icao24"] == icao24]

        callsign = aircraft["callsign"].iloc[0]
        label = callsign if isinstance(callsign, str) and callsign else icao24

        plt.plot(
            aircraft["longitude"],
            aircraft["latitude"],
            marker="o",
            label=label
        )

    plt.title("Observed Aircraft Trajectories")
    plt.xlabel("Longitude [deg]")
    plt.ylabel("Latitude [deg]")
    plt.grid()
    plt.legend()
    plt.tight_layout()
    plt.savefig("plots/aircraft_trajectories.png")
    plt.show()


def plot_altitude_profile(trajectory_data, icao24):
    aircraft = trajectory_data[trajectory_data["icao24"] == icao24].sort_values("time_position")

    elapsed_time = aircraft["time_position"] - aircraft["time_position"].min()

    plt.figure()
    plt.plot(elapsed_time, aircraft["baro_altitude"], marker="o")

    plt.title(f"Altitude Profile - {icao24}")
    plt.xlabel("Elapsed Time [s]")
    plt.ylabel("Barometric Altitude [m]")
    plt.grid()
    plt.tight_layout()
    plt.savefig("plots/altitude_profile.png")
    plt.show()


def plot_velocity_comparison(trajectory_data, icao24):
    aircraft = trajectory_data[trajectory_data["icao24"] == icao24].sort_values("time_position")

    elapsed_time = aircraft["time_position"] - aircraft["time_position"].min()

    plt.figure()
    plt.plot(elapsed_time, aircraft["velocity"], marker="o", label="ADS-B velocity")
    plt.plot(
        elapsed_time,
        aircraft["calculated_velocity_m_s"],
        marker="o",
        label="Calculated velocity"
    )

    plt.title(f"Velocity Comparison - {icao24}")
    plt.xlabel("Elapsed Time [s]")
    plt.ylabel("Velocity [m/s]")
    plt.grid()
    plt.legend()
    plt.tight_layout()
    plt.savefig("plots/velocity_comparison.png")
    plt.show()