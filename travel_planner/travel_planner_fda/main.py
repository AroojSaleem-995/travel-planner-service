from travel_planner_fda.aggregator.data_aggregator import DataAggregator

def main():
    """
    Entry point of the Personalized Travel Planner application.
    Takes user input, processes cities, and displays formatted results.
    """
    print("=== Personalized Travel Planner ===\n")

    # Take user input
    city1 = input("Enter first city: ")
    city2 = input("Enter second city: ")

    # Create aggregator object
    aggregator = DataAggregator()

    # Get aggregated result
    result = aggregator.aggregate(city1, city2)

    # Extract city data
    city1_data = result["city_1"]
    city2_data = result["city_2"]

    # Display formatted output
    print("\nCity Details:\n")

    print(f"{city1_data['name'].title()}")
    print(f"  Coordinates  : Latitude {city1_data['coordinates'][0]}, "
          f"Longitude {city1_data['coordinates'][1]}")
    print(f"  Temperature  : {city1_data['temperature']} °C")
    print(f"  Feels Like   : {city1_data['feels_like']} °C")
    print(f"  Weather      : {city1_data['weather'].title()}\n")

    print(f"{city2_data['name'].title()}")
    print(f"  Coordinates  : Latitude {city2_data['coordinates'][0]}, "
          f"Longitude {city2_data['coordinates'][1]}")
    print(f"  Temperature  : {city2_data['temperature']} °C")
    print(f"  Feels Like   : {city2_data['feels_like']} °C")
    print(f"  Weather      : {city2_data['weather'].title()}\n")

    print(
        f"Geodesic (straight-line) distance between "
        f"{city1_data['name'].title()} and "
        f"{city2_data['name'].title()}: {result['distance_km']} km"
    )


if __name__ == "__main__":
    main()
