import requests
import logging
import os
from dotenv import load_dotenv

# --------------------------------------------------
# Load environment variables from .env file
# --------------------------------------------------
# This allows API keys to be stored securely
load_dotenv()

# --------------------------------------------------
# Logging Configuration
# --------------------------------------------------
# All API-related logs (success & failure) will be
# stored in app.log for debugging and evaluation
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


class AbstractAPIClient:
    """
    AbstractAPIClient is a reusable base class for all API clients.

    Responsibilities:
    - Store the API base URL
    - Load API key securely from environment variables
    - Perform HTTP GET requests
    - Handle HTTP, network, and timeout errors
    - Log successful and failed API calls

    This class ensures consistency and avoids code duplication
    across different API clients (Geocoding, Weather, etc.).
    """

    def __init__(self, base_url: str, api_key_env: str):
        """
        Initializes the API client with base URL and API key.

        Args:
            base_url (str): Base URL of the API endpoint
            api_key_env (str): Environment variable name
                               where the API key is stored

        Raises:
            ValueError: If API key is not found in environment variables
        """
        # Store API base URL
        self.base_url = base_url

        # Load API key securely from environment variable
        self.api_key = os.getenv(api_key_env)

        # Validate API key availability
        if not self.api_key:
            raise ValueError(
                f"API key not found in environment variable: {api_key_env}"
            )

    def get(self, url: str, params: dict) -> dict:
        """
        Performs an HTTP GET request with proper error handling.

        This method is used by all child API clients to
        communicate with external APIs.

        Args:
            url (str): Full API endpoint URL
            params (dict): Query parameters to send with request

        Returns:
            dict: Parsed JSON response from the API

        Raises:
            HTTPError: For HTTP errors (401, 404, 429, etc.)
            ConnectionError: If network connection fails
            Timeout: If request takes too long
            RequestException: For any other request-related issues
        """
        try:
            # Send GET request to API with timeout
            response = requests.get(url, params=params, timeout=10)

            # Raise exception for HTTP error responses
            response.raise_for_status()

            # Log successful API call
            logging.info(f"Successful API call: {url}")

            # Return parsed JSON response
            return response.json()

        except requests.exceptions.HTTPError as e:
            # Handles HTTP errors like 401, 404, 429
            logging.error(f"HTTP error occurred: {e}")
            raise

        except requests.exceptions.ConnectionError:
            # Handles network connection issues
            logging.error("Connection error occurred while calling API")
            raise

        except requests.exceptions.Timeout:
            # Handles request timeout issues
            logging.error("API request timed out")
            raise

        except requests.exceptions.RequestException as e:
            # Handles all other request-related errors
            logging.error(f"Request exception occurred: {e}")
            raise
