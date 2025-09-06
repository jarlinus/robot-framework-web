"""
Modern Web Testing Library for Robot Framework
Provides enhanced web automation capabilities with modern best practices.
"""

import os
import yaml
from pathlib import Path
from typing import Optional, Dict, Any
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from robot.api.deco import keyword, library
from robot.libraries.BuiltIn import BuiltIn


@library(scope='SUITE')
class WebLibrary:
    """Modern Web Testing Library with enhanced capabilities."""
    
    ROBOT_LIBRARY_SCOPE = 'SUITE'
    ROBOT_LIBRARY_VERSION = '2.0.0'
    
    def __init__(self, config_path: str = "config/settings.yaml"):
        """Initialize the Web Library with configuration."""
        self.driver: Optional[webdriver.Remote] = None
        self.wait: Optional[WebDriverWait] = None
        self.config = self._load_config(config_path)
        self.builtin = BuiltIn()
        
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
            'browser': {
                'default': 'chrome',
                'headless': False,
                'window_size': '1920x1080',
                'implicit_wait': 10,
                'page_load_timeout': 30
            },
            'timeouts': {
                'element_wait': 10,
                'page_load': 30
            }
        }
    
    @keyword
    def open_browser_with_config(self, url: str, browser: Optional[str] = None) -> None:
        """
        Open browser with modern configuration.
        
        Args:
            url: URL to navigate to
            browser: Browser name (chrome, firefox, edge). Uses config default if not specified.
        """
        browser = browser or self.config['browser']['default']
        browser = browser.lower()
        
        if browser == 'chrome':
            self._setup_chrome()
        elif browser == 'firefox':
            self._setup_firefox()
        elif browser == 'edge':
            self._setup_edge()
        else:
            raise ValueError(f"Unsupported browser: {browser}")
        
        # Configure timeouts
        self.driver.implicitly_wait(self.config['browser']['implicit_wait'])
        self.driver.set_page_load_timeout(self.config['browser']['page_load_timeout'])
        
        # Set window size
        window_size = self.config['browser']['window_size'].split('x')
        self.driver.set_window_size(int(window_size[0]), int(window_size[1]))
        
        # Initialize WebDriverWait
        self.wait = WebDriverWait(self.driver, self.config['timeouts']['element_wait'])
        
        # Navigate to URL
        self.driver.get(url)
        self.builtin.log(f"Opened {browser} browser and navigated to {url}")
    
    def _setup_chrome(self) -> None:
        """Setup Chrome driver with modern options."""
        options = ChromeOptions()
        
        if self.config['browser']['headless']:
            options.add_argument('--headless=new')
        
        # Modern Chrome options for stability
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--disable-web-security')
        options.add_argument('--allow-running-insecure-content')
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        options.add_experimental_option('useAutomationExtension', False)
        
        service = ChromeService(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
    
    def _setup_firefox(self) -> None:
        """Setup Firefox driver with modern options."""
        options = FirefoxOptions()
        
        if self.config['browser']['headless']:
            options.add_argument('--headless')
        
        service = FirefoxService(GeckoDriverManager().install())
        self.driver = webdriver.Firefox(service=service, options=options)
    
    def _setup_edge(self) -> None:
        """Setup Edge driver with modern options."""
        options = EdgeOptions()
        
        if self.config['browser']['headless']:
            options.add_argument('--headless=new')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        service = EdgeService(EdgeChromiumDriverManager().install())
        self.driver = webdriver.Edge(service=service, options=options)
    
    @keyword
    def wait_and_click_element(self, locator: str, timeout: Optional[int] = None) -> None:
        """
        Wait for element to be clickable and click it.
        
        Args:
            locator: Element locator (supports various strategies)
            timeout: Custom timeout in seconds
        """
        timeout = timeout or self.config['timeouts']['element_wait']
        wait = WebDriverWait(self.driver, timeout)
        
        by, value = self._parse_locator(locator)
        element = wait.until(EC.element_to_be_clickable((by, value)))
        element.click()
        self.builtin.log(f"Clicked element: {locator}")
    
    @keyword
    def wait_and_input_text(self, locator: str, text: str, clear_first: bool = True, timeout: Optional[int] = None) -> None:
        """
        Wait for element and input text.
        
        Args:
            locator: Element locator
            text: Text to input
            clear_first: Whether to clear the field first
            timeout: Custom timeout in seconds
        """
        timeout = timeout or self.config['timeouts']['element_wait']
        wait = WebDriverWait(self.driver, timeout)
        
        by, value = self._parse_locator(locator)
        element = wait.until(EC.element_to_be_clickable((by, value)))
        
        if clear_first:
            element.clear()
        
        element.send_keys(text)
        self.builtin.log(f"Input text '{text}' to element: {locator}")
    
    @keyword
    def wait_for_element_visible(self, locator: str, timeout: Optional[int] = None) -> None:
        """
        Wait for element to be visible.
        
        Args:
            locator: Element locator
            timeout: Custom timeout in seconds
        """
        timeout = timeout or self.config['timeouts']['element_wait']
        wait = WebDriverWait(self.driver, timeout)
        
        by, value = self._parse_locator(locator)
        wait.until(EC.visibility_of_element_located((by, value)))
        self.builtin.log(f"Element is visible: {locator}")
    
    @keyword
    def take_screenshot_on_failure(self) -> None:
        """Take screenshot for debugging failures."""
        if self.driver:
            screenshot_path = f"reports/screenshots/failure_{self.builtin.get_time('epoch')}.png"
            os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
            self.driver.save_screenshot(screenshot_path)
            self.builtin.log(f"Screenshot saved: {screenshot_path}")
    
    def _parse_locator(self, locator: str) -> tuple:
        """
        Parse locator string into By strategy and value.
        Supports: id:, name:, class:, tag:, xpath:, css:, link:, partial_link:
        """
        if ':' in locator:
            strategy, value = locator.split(':', 1)
            strategy_map = {
                'id': By.ID,
                'name': By.NAME,
                'class': By.CLASS_NAME,
                'tag': By.TAG_NAME,
                'xpath': By.XPATH,
                'css': By.CSS_SELECTOR,
                'link': By.LINK_TEXT,
                'partial_link': By.PARTIAL_LINK_TEXT
            }
            return strategy_map.get(strategy.lower(), By.XPATH), value
        else:
            # Default to XPath if no strategy specified
            return By.XPATH, locator
    
    @keyword
    def close_browser(self) -> None:
        """Close the browser and clean up."""
        if self.driver:
            self.driver.quit()
            self.driver = None
            self.wait = None
            self.builtin.log("Browser closed successfully")
    
    def __del__(self):
        """Cleanup on object destruction."""
        self.close_browser()