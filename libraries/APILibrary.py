"""
Modern API Testing Library for Robot Framework
Provides enhanced REST API testing capabilities.
"""

import json
import yaml
from pathlib import Path
from typing import Optional, Dict, Any, Union
import requests
from requests.auth import HTTPBasicAuth, HTTPDigestAuth
from robot.api.deco import keyword, library
from robot.libraries.BuiltIn import BuiltIn
from jsonschema import validate, ValidationError


@library(scope='SUITE')
class APILibrary:
    """Modern API Testing Library with enhanced capabilities."""
    
    ROBOT_LIBRARY_SCOPE = 'SUITE'
    ROBOT_LIBRARY_VERSION = '2.0.0'
    
    def __init__(self, config_path: str = "config/settings.yaml"):
        """Initialize the API Library with configuration."""
        self.session = requests.Session()
        self.base_url = ""
        self.config = self._load_config(config_path)
        self.builtin = BuiltIn()
        self.last_response: Optional[requests.Response] = None
        
    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        try:
            config_file = Path(config_path)
            if not config_file.exists():
                config_file = Path(__file__).parent.parent / config_path
            
            with open(config_file, 'r') as f:
                return yaml.safe_load(f)
        except Exception as e:
            self.builtin.log(f"Failed to load config from {config_path}: {e}", "WARN")
            return self._default_config()
    
    def _default_config(self) -> Dict[str, Any]:
        """Return default configuration."""
        return {
            'timeouts': {
                'api_request': 30
            },
            'environments': {
                'local': {
                    'api_url': 'http://localhost:3000/api'
                }
            }
        }
    
    @keyword
    def set_api_base_url(self, url: str) -> None:
        """
        Set the base URL for API requests.
        
        Args:
            url: Base URL for API endpoints
        """
        self.base_url = url.rstrip('/')
        self.builtin.log(f"API base URL set to: {self.base_url}")
    
    @keyword
    def set_api_headers(self, headers: Union[Dict[str, str], str]) -> None:
        """
        Set default headers for API requests.
        
        Args:
            headers: Dictionary of headers or JSON string
        """
        if isinstance(headers, str):
            headers = json.loads(headers)
        
        self.session.headers.update(headers)
        self.builtin.log(f"API headers updated: {list(headers.keys())}")
    
    @keyword
    def set_api_authentication(self, auth_type: str, username: str = "", password: str = "", token: str = "") -> None:
        """
        Set authentication for API requests.
        
        Args:
            auth_type: Type of authentication (basic, digest, bearer, api_key)
            username: Username for basic/digest auth
            password: Password for basic/digest auth
            token: Token for bearer/api_key auth
        """
        auth_type = auth_type.lower()
        
        if auth_type == 'basic':
            self.session.auth = HTTPBasicAuth(username, password)
        elif auth_type == 'digest':
            self.session.auth = HTTPDigestAuth(username, password)
        elif auth_type == 'bearer':
            self.session.headers['Authorization'] = f'Bearer {token}'
        elif auth_type == 'api_key':
            self.session.headers['X-API-Key'] = token
        else:
            raise ValueError(f"Unsupported auth type: {auth_type}")
        
        self.builtin.log(f"API authentication set: {auth_type}")
    
    @keyword
    def send_get_request(self, endpoint: str, params: Optional[Dict[str, Any]] = None, timeout: Optional[int] = None) -> requests.Response:
        """
        Send GET request to API endpoint.
        
        Args:
            endpoint: API endpoint path
            params: Query parameters
            timeout: Request timeout in seconds
            
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}" if not endpoint.startswith('http') else endpoint
        timeout = timeout or self.config['timeouts']['api_request']
        
        self.last_response = self.session.get(url, params=params, timeout=timeout)
        self._log_request_response('GET', url, params=params)
        
        return self.last_response
    
    @keyword
    def send_post_request(self, endpoint: str, data: Optional[Union[Dict, str]] = None, 
                         json_data: Optional[Dict] = None, timeout: Optional[int] = None) -> requests.Response:
        """
        Send POST request to API endpoint.
        
        Args:
            endpoint: API endpoint path
            data: Form data or string data
            json_data: JSON data
            timeout: Request timeout in seconds
            
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}" if not endpoint.startswith('http') else endpoint
        timeout = timeout or self.config['timeouts']['api_request']
        
        if isinstance(data, str):
            try:
                json_data = json.loads(data)
                data = None
            except json.JSONDecodeError:
                pass
        
        self.last_response = self.session.post(url, data=data, json=json_data, timeout=timeout)
        self._log_request_response('POST', url, data=data, json_data=json_data)
        
        return self.last_response
    
    @keyword
    def send_put_request(self, endpoint: str, data: Optional[Union[Dict, str]] = None,
                        json_data: Optional[Dict] = None, timeout: Optional[int] = None) -> requests.Response:
        """
        Send PUT request to API endpoint.
        
        Args:
            endpoint: API endpoint path
            data: Form data or string data
            json_data: JSON data
            timeout: Request timeout in seconds
            
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}" if not endpoint.startswith('http') else endpoint
        timeout = timeout or self.config['timeouts']['api_request']
        
        if isinstance(data, str):
            try:
                json_data = json.loads(data)
                data = None
            except json.JSONDecodeError:
                pass
        
        self.last_response = self.session.put(url, data=data, json=json_data, timeout=timeout)
        self._log_request_response('PUT', url, data=data, json_data=json_data)
        
        return self.last_response
    
    @keyword
    def send_delete_request(self, endpoint: str, timeout: Optional[int] = None) -> requests.Response:
        """
        Send DELETE request to API endpoint.
        
        Args:
            endpoint: API endpoint path
            timeout: Request timeout in seconds
            
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}" if not endpoint.startswith('http') else endpoint
        timeout = timeout or self.config['timeouts']['api_request']
        
        self.last_response = self.session.delete(url, timeout=timeout)
        self._log_request_response('DELETE', url)
        
        return self.last_response
    
    @keyword
    def verify_response_status(self, expected_status: int) -> None:
        """
        Verify the status code of the last response.
        
        Args:
            expected_status: Expected HTTP status code
        """
        if not self.last_response:
            raise AssertionError("No response available. Send a request first.")
        
        actual_status = self.last_response.status_code
        if actual_status != expected_status:
            raise AssertionError(f"Expected status {expected_status}, but got {actual_status}")
        
        self.builtin.log(f"Response status verified: {actual_status}")
    
    @keyword
    def verify_response_contains(self, expected_text: str) -> None:
        """
        Verify that response body contains expected text.
        
        Args:
            expected_text: Text that should be in response body
        """
        if not self.last_response:
            raise AssertionError("No response available. Send a request first.")
        
        response_text = self.last_response.text
        if expected_text not in response_text:
            raise AssertionError(f"Response does not contain '{expected_text}'")
        
        self.builtin.log(f"Response contains expected text: {expected_text}")
    
    @keyword
    def verify_json_schema(self, schema: Union[Dict, str]) -> None:
        """
        Verify that response JSON matches the provided schema.
        
        Args:
            schema: JSON schema as dict or JSON string
        """
        if not self.last_response:
            raise AssertionError("No response available. Send a request first.")
        
        if isinstance(schema, str):
            schema = json.loads(schema)
        
        try:
            response_json = self.last_response.json()
            validate(instance=response_json, schema=schema)
            self.builtin.log("Response JSON schema validation passed")
        except json.JSONDecodeError:
            raise AssertionError("Response is not valid JSON")
        except ValidationError as e:
            raise AssertionError(f"JSON schema validation failed: {e.message}")
    
    @keyword
    def get_response_json_value(self, json_path: str) -> Any:
        """
        Get value from response JSON using JSONPath-like syntax.
        
        Args:
            json_path: Path to the value (e.g., 'data.users[0].name')
            
        Returns:
            Value from JSON response
        """
        if not self.last_response:
            raise AssertionError("No response available. Send a request first.")
        
        try:
            response_json = self.last_response.json()
            return self._get_json_value(response_json, json_path)
        except json.JSONDecodeError:
            raise AssertionError("Response is not valid JSON")
    
    def _get_json_value(self, data: Any, path: str) -> Any:
        """Extract value from JSON data using simple path notation."""
        keys = path.split('.')
        current = data
        
        for key in keys:
            if '[' in key and ']' in key:
                # Handle array access like 'users[0]'
                field_name = key.split('[')[0]
                index = int(key.split('[')[1].split(']')[0])
                current = current[field_name][index]
            else:
                current = current[key]
        
        return current
    
    def _log_request_response(self, method: str, url: str, **kwargs) -> None:
        """Log request and response details."""
        self.builtin.log(f"{method} {url}")
        if kwargs.get('params'):
            self.builtin.log(f"Params: {kwargs['params']}")
        if kwargs.get('data'):
            self.builtin.log(f"Data: {kwargs['data']}")
        if kwargs.get('json_data'):
            self.builtin.log(f"JSON: {kwargs['json_data']}")
        
        if self.last_response:
            self.builtin.log(f"Response Status: {self.last_response.status_code}")
            self.builtin.log(f"Response Headers: {dict(self.last_response.headers)}")
    
    @keyword
    def get_last_response(self) -> Optional[requests.Response]:
        """Get the last response object."""
        return self.last_response