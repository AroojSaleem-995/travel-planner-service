import logging
from travel_planner_fda.clients.abstract_client import AbstractAPIClient

class WeatherClient(AbstractAPIClient):
    """
    WeatherClient fetches current weather information
    for a location using the OpenWeatherMap API.

    This class inherits from AbstractAPIClient, which provides:
    - Secure API key loading
    - HTTP GET request handling
    - Network and HTTP error handling
    """

    def __init__(self):
        """
        Initializes the WeatherClient with:
        - OpenWeatherMap API base URL
        - API key loaded from environment variables
        """
        super().__init__(
            base_url="https://api.openweathermap.org/data/2.5/weather",
            api_key_env="OPENWEATHER_KEY"
        )

    def get_weather(self, lat: float, lon: float) -> dict:
        """
        Fetches current weather details using geographic coordinates.

        Args:
            lat (float): Latitude of the location
            lon (float): Longitude of the location

        Returns:
            dict: A dictionary containing:
                - temp (float): Current temperature in Celsius
                - feels_like (float): Feels-like temperature in Celsius
                - weather (str): Weather description (e.g., clear sky, haze)

        Raises:
            KeyError: If expected weather fields are missing
            IndexError: If weather data list is empty or malformed
        """
        # Query parameters required by OpenWeatherMap API
        params = {
            "lat": lat,            # Latitude of the location
            "lon": lon,            # Longitude of the location
            "appid": self.api_key, # API key for authentication
            "units": "metric"      # Return temperature in Celsius
        }

        # Make API request using inherited get() method
        data = self.get(self.base_url, params)

        try:
            # Extract temperature details from API response
            temp = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]

            # Extract weather description
            weather_desc = data["weather"][0]["description"]

            # Log successful weather data retrieval
            logging.info("Weather data fetched successfully")

            # Return structured weather information
            return {
                "temp": temp,
                "feels_like": feels_like,
                "weather": weather_desc
            }

        except (KeyError, IndexError) as e:
            # Log any issues with weather data parsing
            logging.error(f"Weather data parsing error: {e}")
            raise
