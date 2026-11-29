"""
OTHRYS Fleet Sentinel - Live vital checks for deployed services.
"""

import unittest
from unittest.mock import patch, MagicMock
import urllib.request
import urllib.error
from datetime import datetime


def check_vital(url: str, expected_status: int = 200, timeout: int = 10) -> dict:
    """
    Check a vital endpoint and return the result.
    
    Args:
        url: The URL to check
        expected_status: Expected HTTP status code (default 200)
        timeout: Request timeout in seconds
    
    Returns:
        dict with keys: 'url', 'status', 'passed', 'error', 'timestamp'
    """
    result = {
        'url': url,
        'status': None,
        'passed': False,
        'error': None,
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    }
    
    try:
        request = urllib.request.Request(url, method='GET')
        request.add_header('User-Agent', 'FleetSentinel/1.0')
        
        with urllib.request.urlopen(request, timeout=timeout) as response:
            result['status'] = response.status
            result['passed'] = (response.status == expected_status)
            
    except urllib.error.HTTPError as e:
        result['status'] = e.code
        result['error'] = str(e)
        result['passed'] = (e.code == expected_status)
    except urllib.error.URLError as e:
        result['error'] = f"URL Error: {e.reason}"
    except Exception as e:
        result['error'] = str(e)
    
    return result


def check_privacy_link(base_url: str = "https://othrys.be") -> dict:
    """
    Check the privacy link vital for FreeQR.
    
    Returns:
        dict with check result
    """
    privacy_url = f"{base_url}/legal/privacy"
    return check_vital(privacy_url, expected_status=200)


def run_fleet_vitals() -> list:
    """
    Run all fleet vital checks.
    
    Returns:
        list of check result dicts
    """
    results = []
    
    # Check FreeQR privacy link
    results.append(check_privacy_link())
    
    return results


class TestFleetSentinel(unittest.TestCase):
    """Tests for fleet sentinel vital checks."""
    
    @patch('urllib.request.urlopen')
    def test_check_vital_success(self, mock_urlopen):
        """Test successful vital check."""
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response
        
        result = check_vital('https://example.com/test')
        
        self.assertEqual(result['status'], 200)
        self.assertTrue(result['passed'])
        self.assertIsNone(result['error'])
    
    @patch('urllib.request.urlopen')
    def test_check_vital_http_error(self, mock_urlopen):
        """Test vital check with HTTP error."""
        mock_urlopen.side_effect = urllib.error.HTTPError(
            'https://example.com/test', 402, 'Payment Required', {}, None
        )
        
        result = check_vital('https://example.com/test', expected_status=402)
        
        self.assertEqual(result['status'], 402)
        self.assertTrue(result['passed'])
    
    @patch('urllib.request.urlopen')
    def test_check_vital_timeout(self, mock_urlopen):
        """Test vital check with timeout."""
        mock_urlopen.side_effect = urllib.error.URLError('Timeout')
        
        result = check_vital('https://example.com/test')
        
        self.assertFalse(result['passed'])
        self.assertIn('Timeout', result['error'])
    
    @patch('urllib.request.urlopen')
    def test_check_privacy_link_success(self, mock_urlopen):
        """Test privacy link check success."""
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response
        
        result = check_privacy_link('https://othrys.be')
        
        self.assertEqual(result['status'], 200)
        self.assertTrue(result['passed'])
    
    @patch('urllib.request.urlopen')
    def test_check_privacy_link_402(self, mock_urlopen):
        """Test privacy link returns 402 (payment required)."""
        mock_urlopen.side_effect = urllib.error.HTTPError(
            'https://othrys.be/legal/privacy', 402, 'Payment Required', {}, None
        )
        
        result = check_privacy_link('https://othrys.be')
        
        # 402 is not a valid privacy page status, should fail
        self.assertEqual(result['status'], 402)
        self.assertFalse(result['passed'])
    
    @patch('urllib.request.urlopen')
    def test_run_fleet_vitals(self, mock_urlopen):
        """Test running all fleet vitals."""
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.__enter__ = MagicMock(return_value=mock_response)
        mock_response.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_response
        
        results = run_fleet_vitals()
        
        self.assertEqual(len(results), 1)
        self.assertTrue(results[0]['passed'])


if __name__ == '__main__':
    unittest.main()
