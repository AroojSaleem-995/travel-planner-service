import logging
from geopy.distance import geodesic
from travel_planner_fda.clients.geocoding_client import GeocodingClient
from travel_planner_fda.clients.weather_client import WeatherClient

# --------------------------------------------------
# Logging Configuration
# --------------------------------------------------
# All logs (info, errors) will be written to app.log
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class DataAggregator:
    """
    DataAggregator is responsible for combining data
    from multiple API clients and producing a unified result.

    Responsibilities:
    - Convert city names into geographic coordinates
    - Fetch weather information for each city
    - Calculate the distance between two cities
    - Return clean, structured output

    This class acts as the core business logic layer
    of the Travel Planner application.
    """

    def __init__(self):
        """
        Initializes the DataAggregator by creating
        instances of required API clients.
        """
        # Client used to convert city names to latitude & longitude
        self.geo_client = GeocodingClient()

        # Client used to fetch weather information
        self.weather_client = WeatherClient()

        logging.info("DataAggregator initialized with API clients.")

    def _process_city(self, city_name):
        """
        Processes a single city by fetching its coordinates
        and corresponding weather information.

        This is a helper (private) method used internally
        by the aggregate() method.

        Args:
            city_name (str): Name of the city provided by the user

        Returns:
            dict: A dictionary containing:
                - city name
                - geographic coordinates
                - temperature
                - feels-like temperature
                - weather description

        Raises:
            KeyError: If expected fields are missing in API response
            Exception: For any unexpected failure
        """
        try:
            logging.info(f"Processing city: {city_name}")

            # Fetch latitude and longitude using Geocoding API
            location = self.geo_client.get_coordinates(city_name)
            lat = location["lat"]
            lon = location["lon"]

            # Fetch weather data using latitude & longitude
            weather = self.weather_client.get_weather(lat, lon)

            # Combine city and weather data into one dictionary
            return {
                "name": city_name,
                "coordinates": (lat, lon),
                "temperature": weather["temp"],
                "feels_like": weather["feels_like"],
                "weather": weather["weather"]
            }

        except KeyError as e:
            # Raised if expected keys are missing in API response
            logging.error(f"Missing expected field for city {city_name}: {e}")
            raise

        except Exception as e:
            # Catch any other unexpected errors
            logging.error(f"Failed to process city {city_name}: {e}")
            raise

    def aggregate(self, city_1, city_2):
        """
        Aggregates data for two cities and calculates
        the distance between them.

        Steps:
        1. Process first city (coordinates + weather)
        2. Process second city (coordinates + weather)
        3. Calculate distance using geopy
        4. Return unified result

        Args:
            city_1 (str): Name of the first city
            city_2 (str): Name of the second city

        Returns:
            dict: A dictionary containing:
                - city_1 data
                - city_2 data
                - distance between cities in kilometers

        Raises:
            Exception: If aggregation process fails
        """
        try:
            logging.info("Starting aggregation process.")

            # Process both cities individually
            city1_data = self._process_city(city_1)
            city2_data = self._process_city(city_2)

            # Calculate distance between two coordinate points
            distance_km = geodesic(
                city1_data["coordinates"],
                city2_data["coordinates"]
            ).km

            logging.info(
                f"Distance calculated between {city_1} and {city_2}: {distance_km:.2f} km"
            )

            # Return final aggregated result
            return {
                "city_1": city1_data,
                "city_2": city2_data,
                "distance_km": round(distance_km, 2)
            }

        except Exception as e:
            # Log and re-raise any failure during aggregation
            logging.error(f"Aggregation failed: {e}")
            raise
