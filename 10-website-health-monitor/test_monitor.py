
import unittest
from unittest.mock import patch, Mock

from monitor import check_website


class TestWebsiteMonitor(unittest.TestCase):

    @patch("monitor.requests.get")
    def test_successful_website(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.ok = True

        mock_get.return_value = mock_response

        result = check_website("https://example.com")

        self.assertEqual(result["status"], "UP")
        self.assertEqual(result["status_code"], 200)

    @patch("monitor.requests.get")
    def test_failed_website(self, mock_get):
        mock_get.side_effect = (
            __import__("requests").exceptions.ConnectionError(
                "Connection failed"
            )
        )

        result = check_website("https://example.com")

        self.assertEqual(result["status"], "DOWN")
        self.assertIsNone(result["status_code"])

    @patch("monitor.requests.get")
    def test_server_error(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 500
        mock_response.ok = False

        mock_get.return_value = mock_response

        result = check_website("https://example.com")

        self.assertEqual(result["status"], "DOWN")
        self.assertEqual(result["status_code"], 500)


if __name__ == "__main__":
    unittest.main()
