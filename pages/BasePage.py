"""
Base Page Object for Robot Framework Web Testing
Provides common functionality for all page objects.
"""

from typing import Optional
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from robot.libraries.BuiltIn import BuiltIn


class BasePage:
    """Base class for all page objects."""
    
    def __init__(self, driver: WebDriver, timeout: int = 10):
        """
        Initialize base page.
        
        Args:
            driver: WebDriver instance
            timeout: Default timeout for waits
        """
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
        self.builtin = BuiltIn()
    
    def navigate_to(self, url: str) -> None:
        """Navigate to a specific URL."""
        self.driver.get(url)
        self.builtin.log(f"Navigated to: {url}")
    
    def get_title(self) -> str:
        """Get page title."""
        return self.driver.title
    
    def get_current_url(self) -> str:
        """Get current URL."""
        return self.driver.current_url
    
    def wait_for_element(self, locator: tuple, timeout: Optional[int] = None) -> None:
        """
        Wait for element to be present.
        
        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout
        """
        wait_time = timeout or self.timeout
        wait = WebDriverWait(self.driver, wait_time)
        wait.until(EC.presence_of_element_located(locator))
    
    def wait_for_element_visible(self, locator: tuple, timeout: Optional[int] = None) -> None:
        """
        Wait for element to be visible.
        
        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout
        """
        wait_time = timeout or self.timeout
        wait = WebDriverWait(self.driver, wait_time)
        wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_element_clickable(self, locator: tuple, timeout: Optional[int] = None) -> None:
        """
        Wait for element to be clickable.
        
        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout
        """
        wait_time = timeout or self.timeout
        wait = WebDriverWait(self.driver, wait_time)
        wait.until(EC.element_to_be_clickable(locator))
    
    def click_element(self, locator: tuple, timeout: Optional[int] = None) -> None:
        """
        Click an element after waiting for it to be clickable.
        
        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout
        """
        self.wait_for_element_clickable(locator, timeout)
        element = self.driver.find_element(*locator)
        element.click()
        self.builtin.log(f"Clicked element: {locator}")
    
    def input_text(self, locator: tuple, text: str, clear_first: bool = True, timeout: Optional[int] = None) -> None:
        """
        Input text into an element.
        
        Args:
            locator: Tuple of (By, value)
            text: Text to input
            clear_first: Whether to clear field first
            timeout: Custom timeout
        """
        self.wait_for_element_clickable(locator, timeout)
        element = self.driver.find_element(*locator)
        
        if clear_first:
            element.clear()
        
        element.send_keys(text)
        self.builtin.log(f"Input text '{text}' to element: {locator}")
    
    def get_text(self, locator: tuple, timeout: Optional[int] = None) -> str:
        """
        Get text from an element.
        
        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout
            
        Returns:
            Element text
        """
        self.wait_for_element_visible(locator, timeout)
        element = self.driver.find_element(*locator)
        return element.text
    
    def get_attribute(self, locator: tuple, attribute: str, timeout: Optional[int] = None) -> str:
        """
        Get attribute value from an element.
        
        Args:
            locator: Tuple of (By, value)
            attribute: Attribute name
            timeout: Custom timeout
            
        Returns:
            Attribute value
        """
        self.wait_for_element(locator, timeout)
        element = self.driver.find_element(*locator)
        return element.get_attribute(attribute)
    
    def is_element_visible(self, locator: tuple) -> bool:
        """
        Check if element is visible.
        
        Args:
            locator: Tuple of (By, value)
            
        Returns:
            True if element is visible, False otherwise
        """
        try:
            element = self.driver.find_element(*locator)
            return element.is_displayed()
        except:
            return False
    
    def is_element_present(self, locator: tuple) -> bool:
        """
        Check if element is present in DOM.
        
        Args:
            locator: Tuple of (By, value)
            
        Returns:
            True if element is present, False otherwise
        """
        try:
            self.driver.find_element(*locator)
            return True
        except:
            return False
    
    def scroll_to_element(self, locator: tuple, timeout: Optional[int] = None) -> None:
        """
        Scroll to an element.
        
        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout
        """
        self.wait_for_element(locator, timeout)
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        self.builtin.log(f"Scrolled to element: {locator}")
    
    def take_screenshot(self, filename: str) -> None:
        """
        Take a screenshot.
        
        Args:
            filename: Screenshot filename
        """
        import os
        os.makedirs("reports/screenshots", exist_ok=True)
        screenshot_path = f"reports/screenshots/{filename}"
        self.driver.save_screenshot(screenshot_path)
        self.builtin.log(f"Screenshot saved: {screenshot_path}")