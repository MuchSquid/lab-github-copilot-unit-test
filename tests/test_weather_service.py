import pytest
from unittest.mock import patch, MagicMock

from weather_service import get_weather


class TestGetWeather:
    """Tests for the get_weather function."""

    @patch("weather_service.requests.get")
    def test_returns_json_response(self, mock_get):
        """Should return parsed JSON from the API response."""
        mock_response = MagicMock()
        mock_response.json.return_value = {"temp": 25, "condition": "sunny"}
        mock_get.return_value = mock_response

        result = get_weather("Madrid")

        assert result == {"temp": 25, "condition": "sunny"}

    @patch("weather_service.requests.get")
    def test_calls_correct_url(self, mock_get):
        """Should call the weather API with the correct location in the URL."""
        mock_response = MagicMock()
        mock_response.json.return_value = {}
        mock_get.return_value = mock_response

        get_weather("London")

        mock_get.assert_called_once_with(
            "https://api.weather.com/v3/weather/London"
        )

    @patch("weather_service.requests.get")
    def test_handles_different_locations(self, mock_get):
        """Should correctly interpolate different location names."""
        mock_response = MagicMock()
        mock_response.json.return_value = {"city": "New York"}
        mock_get.return_value = mock_response

        get_weather("New York")

        mock_get.assert_called_once_with(
            "https://api.weather.com/v3/weather/New York"
        )

    @patch("weather_service.requests.get")
    def test_returns_complex_json(self, mock_get):
        """Should handle complex nested JSON responses."""
        expected = {
            "location": "Tokyo",
            "temperature": {"celsius": 18, "fahrenheit": 64},
            "forecast": [
                {"day": "Mon", "high": 20},
                {"day": "Tue", "high": 22},
            ],
        }
        mock_response = MagicMock()
        mock_response.json.return_value = expected
        mock_get.return_value = mock_response

        result = get_weather("Tokyo")

        assert result == expected

    @patch("weather_service.requests.get")
    def test_api_connection_error_propagates(self, mock_get):
        """Should propagate ConnectionError when the API is unreachable."""
        mock_get.side_effect = ConnectionError("API unreachable")

        with pytest.raises(ConnectionError):
            get_weather("Paris")

    @patch("weather_service.requests.get")
    def test_api_timeout_propagates(self, mock_get):
        """Should propagate TimeoutError when the API times out."""
        mock_get.side_effect = TimeoutError("Request timed out")

        with pytest.raises(TimeoutError):
            get_weather("Berlin")

    @patch("weather_service.requests.get")
    def test_invalid_json_propagates(self, mock_get):
        """Should propagate ValueError when JSON decoding fails."""
        mock_response = MagicMock()
        mock_response.json.side_effect = ValueError("Invalid JSON")
        mock_get.return_value = mock_response

        with pytest.raises(ValueError):
            get_weather("Sydney")

    @patch("weather_service.requests.get")
    def test_empty_location(self, mock_get):
        """Should call API even with an empty location string."""
        mock_response = MagicMock()
        mock_response.json.return_value = {}
        mock_get.return_value = mock_response

        get_weather("")

        mock_get.assert_called_once_with(
            "https://api.weather.com/v3/weather/"
        )

    @patch("weather_service.requests.get")
    def test_json_called_once(self, mock_get):
        """Should call .json() exactly once per request."""
        mock_response = MagicMock()
        mock_response.json.return_value = {"data": "test"}
        mock_get.return_value = mock_response

        get_weather("Rome")

        mock_response.json.assert_called_once()
