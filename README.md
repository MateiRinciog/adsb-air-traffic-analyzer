# ADS-B Air Traffic Analyzer

A Python-based air traffic analysis project that collects live ADS-B aircraft data from the OpenSky Network API, processes and validates the data, reconstructs short aircraft trajectories, and calculates flight and movement statistics.

The project was developed as part of an aerospace engineering and Python portfolio, with a focus on air traffic surveillance, real-world data processing, and engineering calculations.

---

## Project Objectives

The main objectives of this project are to:

- Retrieve live aircraft state data from the OpenSky Network REST API
- Convert API JSON responses into structured pandas DataFrames
- Clean and validate real-world ADS-B data
- Classify aircraft flight states
- Collect multiple traffic snapshots over time
- Track individual aircraft using their ICAO24 identifiers
- Reconstruct short aircraft trajectories
- Calculate geographic distances between successive positions
- Estimate aircraft velocity and vertical rate from trajectory data
- Generate aircraft-level summary statistics
- Visualize aircraft trajectories and flight parameters
- Validate core functionality using automated tests

---

## Data Source

The project uses live aircraft state vectors provided by the OpenSky Network REST API.

Each observation can contain information such as:

- ICAO24 aircraft identifier
- Callsign
- Origin country
- Timestamp
- Latitude
- Longitude
- Barometric altitude
- Geometric altitude
- Ground velocity
- True track
- Vertical rate
- On-ground status
- Squawk code
- Position source

The API data is dynamic, meaning that results change between executions depending on the aircraft currently visible in the selected geographic region.

---

## Data Collection

Instead of analyzing a static dataset, the application collects multiple snapshots of live air traffic.

The collection process follows:

```text
OpenSky API
    ↓
Snapshot 1
    ↓
Wait
    ↓
Snapshot 2
    ↓
Wait
    ↓
...
    ↓
Combined dataset
```

Each observation receives a `snapshot_time` value so that aircraft positions can be compared over time.

Aircraft are identified using their `icao24` identifier.

---

## Data Cleaning

The cleaning stage:

- Creates a copy of the raw dataset
- Removes observations missing essential fields:
  - `icao24`
  - `time_position`
  - `longitude`
  - `latitude`
- Removes leading and trailing spaces from callsigns
- Converts callsigns to uppercase
- Removes duplicate observations based on:
  - `icao24`
  - `time_position`

Missing values in fields such as `baro_altitude` or `vertical_rate` are preserved because missing information is not equivalent to a value of zero.

---

## Data Validation

The project validates several physical and logical constraints.

Checks include:

- Latitude must be between -90° and 90°
- Longitude must be between -180° and 180°
- Velocity must not be negative
- True track must be within the valid angular range
- Position timestamps must be positive
- Missing barometric altitude values are counted
- Missing vertical rate values are counted
- Aircraft reported on the ground are counted separately

Validation reports possible problems without automatically modifying the data.

---

## Flight State Classification

Each aircraft observation is classified into one of five states:

```text
GROUND
CLIMB
LEVEL
DESCENT
UNKNOWN
```

The classification uses the aircraft's `on_ground` status and vertical rate.

The current thresholds are:

```text
on_ground = True          → GROUND

vertical_rate > 0.5 m/s   → CLIMB

vertical_rate < -0.5 m/s  → DESCENT

-0.5 ≤ vertical_rate
     ≤ 0.5 m/s            → LEVEL

missing vertical_rate     → UNKNOWN
```

The tolerance around zero prevents small vertical-rate fluctuations from incorrectly classifying level flight as climb or descent.

---

## Aircraft Trajectory Reconstruction

Multiple snapshots allow the same aircraft to be observed at different moments.

The data is grouped using:

```python
groupby("icao24")
```

and sorted chronologically.

Previous positions are obtained using `shift()` separately for each aircraft.

Conceptually:

```text
Aircraft A

Position 1
   ↓
Position 2
   ↓
Position 3
   ↓
Position 4
```

This allows movement between successive observations to be calculated without mixing observations belonging to different aircraft.

---

## Geographic Distance Calculation

The project calculates the distance between successive latitude/longitude coordinates using the Haversine formula.

For two geographic positions:

```text
P1 = (latitude1, longitude1)
P2 = (latitude2, longitude2)
```

the great-circle distance is calculated using:

```text
a = sin²(Δφ / 2)
    + cos(φ1) cos(φ2) sin²(Δλ / 2)

c = 2 atan2(√a, √(1-a))

d = R × c
```

where:

```text
R = 6371 km
```

is the approximate mean radius of the Earth.

This is more appropriate than applying the Pythagorean theorem directly to latitude and longitude coordinates.

---

## Calculated Velocity

The project independently estimates aircraft ground velocity using consecutive geographic positions.

```text
velocity = distance / time
```

or:

```text
V = Δs / Δt
```

The calculated velocity can then be compared with the velocity reported by the ADS-B state vector.

---

## Calculated Vertical Rate

Vertical rate can also be estimated from successive altitude measurements:

```text
vertical_rate = altitude_change / time_change
```

or:

```text
Vz = Δh / Δt
```

This provides an additional engineering calculation and can be useful when the ADS-B vertical-rate field is unavailable.

---

## Aircraft Summary

The project generates an aggregated summary for each observed aircraft.

Metrics include:

- ICAO24 identifier
- Callsign
- Origin country
- Number of observations
- First observation time
- Last observation time
- Observation duration
- Total observed distance
- Average reported velocity
- Maximum reported velocity
- Average calculated velocity
- Average barometric altitude
- Maximum barometric altitude

The resulting summary is stored as a separate CSV file.

---

## Visualizations

The project generates several plots.

### Aircraft Trajectories

Displays the longitude/latitude paths of selected aircraft.

![Aircraft Trajectories](plots/aircraft_trajectories.png)

### Altitude Profile

Shows how the barometric altitude of a selected aircraft changes during the observation period.

![Altitude Profile](plots/altitude_profile.png)

### Velocity Comparison

Compares the ADS-B reported velocity with the velocity independently calculated from geographic displacement.

![Velocity Comparison](plots/velocity_comparison.png)

---

## Generated Data

The application saves processed results in:

```text
data/trajectory_data.csv
data/aircraft_summary.csv
```

`trajectory_data.csv` contains the individual aircraft observations and calculated trajectory parameters.

`aircraft_summary.csv` contains one aggregated row per aircraft.

---

## Project Structure

```text
adsb-air-traffic-analyzer/
│
├── data/
│   ├── trajectory_data.csv
│   └── aircraft_summary.csv
│
├── plots/
│   ├── aircraft_trajectories.png
│   ├── altitude_profile.png
│   └── velocity_comparison.png
│
├── src/
│   ├── __init__.py
│   ├── analysis.py
│   ├── calculations.py
│   ├── cleaning.py
│   ├── collector.py
│   ├── data_fetcher.py
│   ├── validation.py
│   └── visualization.py
│
├── tests/
│   ├── test_analysis.py
│   ├── test_calculations.py
│   └── test_cleaning.py
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

## Module Responsibilities

### `data_fetcher.py`

Connects to the OpenSky Network API and converts the JSON response into a pandas DataFrame.

### `collector.py`

Collects several air traffic snapshots over time and combines them into one dataset.

### `cleaning.py`

Cleans essential fields, normalizes callsigns, and removes duplicate observations.

### `validation.py`

Checks geographic, temporal, and physical data constraints.

### `calculations.py`

Contains engineering and geographic calculations such as the Haversine distance.

### `analysis.py`

Classifies aircraft states, reconstructs trajectories, calculates derived parameters, and generates aircraft-level summaries.

### `visualization.py`

Generates trajectory, altitude, and velocity plots.

### `main.py`

Coordinates the complete application workflow.

---

## Technologies

- Python
- pandas
- NumPy
- Matplotlib
- Requests
- pytest
- REST APIs
- JSON
- ADS-B aircraft data

---

## Installation

Clone the repository:

```bash
git clone https://github.com/MateiRinciog/adsb-air-traffic-analyzer.git
```

Enter the project directory:

```bash
cd adsb-air-traffic-analyzer
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate.bat
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Run:

```bash
python main.py
```

The application will:

1. Collect several live ADS-B snapshots
2. Clean and validate the data
3. Classify aircraft states
4. Reconstruct aircraft trajectories
5. Calculate distances and velocities
6. Generate aircraft summaries
7. Save CSV outputs
8. Generate plots

---

## Automated Testing

The project includes automated tests for:

- Haversine distance calculations
- Flight-state classification
- Missing vertical-rate handling
- Data cleaning
- Duplicate removal
- Callsign normalization

Run the tests with:

```bash
python -m pytest
```

Current test result:

```text
8 passed
```

---

## Engineering and Software Concepts

This project combines aerospace and software engineering concepts including:

- ADS-B surveillance
- Air traffic monitoring
- Aircraft state vectors
- Geographic coordinate systems
- Great-circle distance
- Aircraft kinematics
- Vertical motion
- Time-series observations
- REST API communication
- JSON processing
- Data validation
- Data cleaning
- Vectorized numerical calculations
- Modular Python architecture
- Automated testing

---

## Limitations

The project reconstructs short trajectories from periodically sampled OpenSky state vectors.

It is not intended to reproduce a certified air traffic surveillance or Air Traffic Management system.

Trajectory accuracy depends on:

- OpenSky data availability
- Aircraft reporting frequency
- Sensor coverage
- Missing state-vector fields
- Snapshot sampling interval

The project analyzes publicly available state information and does not decode raw ADS-B radio signals.

---

## Possible Future Improvements

Potential extensions include:

- Longer aircraft tracking sessions
- Interactive geographic maps
- Filtering by altitude, country, or flight state
- Automatic anomaly detection
- More advanced trajectory prediction
- Database storage
- Real-time dashboard
- Conflict detection between aircraft

Aircraft conflict detection is intentionally left for a separate, more advanced project.

---

## Development Process and AI Assistance

ChatGPT was used as a learning and development assistant during the project.

AI assistance included:

- Defining the project scope and development roadmap
- Explaining REST APIs, HTTP requests, and JSON
- Explaining OpenSky state-vector fields
- Explaining pandas operations such as `groupby()`, `shift()`, and `agg()`
- Explaining the Haversine distance calculation
- Reviewing code written during development
- Identifying bugs and suggesting corrections
- Suggesting the modular project architecture
- Assisting with automated test cases
- Assisting with documentation and README preparation

The project was developed progressively, with the code executed, inspected, tested, and refined throughout the development process.