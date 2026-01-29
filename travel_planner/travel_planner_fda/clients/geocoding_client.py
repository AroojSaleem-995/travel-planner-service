import logging
from travel_planner_fda.clients.abstract_client import AbstractAPIClient


class GeocodingClient(AbstractAPIClient):
    """
    GeocodingClient fetches geographic coordinates (latitude and longitude)
    for a given city using the OpenCage Geocoding API.

    This class inherits from AbstractAPIClient, which provides:
    - Secure API key loading
    - HTTP GET request handling
    - Network and HTTP error handling
    """

    def __init__(self):
        """
        Initializes the GeocodingClient with:
        - OpenCage Geocoding API base URL
        - API key loaded from environment variables
        """
        super().__init__(
            base_url="https://api.opencagedata.com/geocode/v1/json",
            api_key_env="OPENCAGE_KEY"
        )

    def get_coordinates(self, city: str) -> dict:
        """
        Fetches latitude and longitude for a given city name.

        Args:
            city (str): Name of the city provided by the user

        Returns:
            dict: A dictionary containing:
                - city (str): City name
                - lat (float): Latitude of the city
                - lon (float): Longitude of the city

        Raises:
            ValueError: If city name is invalid or no results are found
            KeyError: If expected fields are missing in API response
            IndexError: If response structure is unexpected
        """
        # Query parameters required by OpenCage API
        params = {
            "q": city,          # City name to search
            "key": self.api_key # API key for authentication
        }

        # Make API request using inherited get() method
        data = self.get(self.base_url, params)

        try:
            # Extract search results from API response
            results = data["results"]

            # If no results are returned, city name is likely invalid
            if not results:
                raise ValueError("No results found for the given city")

            # Extract geometry information (lat & lon)
            location = results[0]["geometry"]
            lat = location["lat"]
            lon = location["lng"]

            # Log successful coordinate retrieval
            logging.info(f"Coordinates fetched for city: {city}")

            # Return cleaned and structured data
            return {
                "city": city,
                "lat": lat,
                "lon": lon
            }

        except (KeyError, IndexError, ValueError) as e:
            # Log any parsing or validation errors
            logging.error(f"Geocoding error for city '{city}': {e}")
            raise
