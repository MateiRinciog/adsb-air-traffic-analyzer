def validation(flight_data):
    
    invalid_latitude = flight_data[(flight_data["latitude"] < -90) | (flight_data["latitude"] > 90)]
    
    invalid_longitude = flight_data[(flight_data["longitude"] < -180) | (flight_data["longitude"] > 180)]
    
    invalid_velocity = flight_data[flight_data["velocity"] < 0]
    
    invalid_true_track = flight_data[(flight_data["true_track"] < 0) | (flight_data["true_track"] >= 360) ]
        
    invalid_time_position = flight_data[flight_data["time_position"] <= 0 ]
    
    missing_baro = flight_data["baro_altitude"].isna().sum()
    
    missing_vertical_rate = flight_data["vertical_rate"].isna().sum()
    
    on_ground = flight_data[flight_data["on_ground"]] 
    
    invalid_latitude_count = invalid_latitude.shape[0]
    invalid_longitude_count = invalid_longitude.shape[0]
    invalid_velocity_count = invalid_velocity.shape[0]
    invalid_true_track_count = invalid_true_track.shape[0]
    invalid_time_position_count = invalid_time_position.shape[0]
    on_ground_count = on_ground.shape[0]

    print("\nVALIDATION SUMMARY")
    print("-" * 40)
    print(f"Invalid latitude: {invalid_latitude_count}")
    print(f"Invalid longitude: {invalid_longitude_count}")
    print(f"Invalid velocity: {invalid_velocity_count}")
    print(f"Invalid true track: {invalid_true_track_count}")
    print(f"Invalid time position: {invalid_time_position_count}")
    print(f"Missing barometric altitude: {missing_baro}")
    print(f"Missing vertical rate: {missing_vertical_rate}")
    print(f"Aircraft on ground: {on_ground_count}") 
    
           