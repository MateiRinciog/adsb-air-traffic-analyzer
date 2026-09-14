def clean_data(flight_data):
    
    cleaned_data = flight_data.copy()
    cleaned_data = cleaned_data.dropna(subset = ["icao24", "time_position", "longitude", "latitude"])
    cleaned_data["callsign"] = cleaned_data["callsign"].str.strip().str.upper()
    cleaned_data = cleaned_data.drop_duplicates(subset = ["icao24", "time_position"])
    
    return cleaned_data