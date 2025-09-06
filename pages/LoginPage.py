"""
Login Page Object for demonstration
"""

from selenium.webdriver.common.by import By
from pages.BasePage import BasePage


class LoginPage(BasePage):
    """Login page object with modern practices."""
    
    # Locators
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Forgot Password?")
    REMEMBER_ME_CHECKBOX = (By.ID, "remember-me")
    
    def __init__(self, driver, timeout=10):
        """Initialize login page."""
        super().__init__(driver, timeout)
        self.url = "/login"
    
    def navigate_to_login(self, base_url: str) -> None:
        """Navigate to login page."""
        full_url = f"{base_url.rstrip('/')}{self.url}"
        self.navigate_to(full_url)
    
    def enter_username(self, username: str) -> None:
        """Enter username in the username field."""
        self.input_text(self.USERNAME_FIELD, username)
    
    def enter_password(self, password: str) -> None:
        """Enter password in the password field."""
        self.input_text(self.PASSWORD_FIELD, password)
    
    def click_login(self) -> None:
        """Click the login button."""
        self.click_element(self.LOGIN_BUTTON)
    
    def login(self, username: str, password: str) -> None:
        """
        Complete login flow.
        
        Args:
            username: Username to login with
            password: Password to login with
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        self.builtin.log(f"Logged in with username: {username}")
    
    def get_error_message(self) -> str:
        """Get error message text."""
        return self.get_text(self.ERROR_MESSAGE)
    
    def is_error_message_visible(self) -> bool:
        """Check if error message is visible."""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def click_forgot_password(self) -> None:
        """Click forgot password link."""
        self.click_element(self.FORGOT_PASSWORD_LINK)
    
    def toggle_remember_me(self) -> None:
        """Toggle remember me checkbox."""
        self.click_element(self.REMEMBER_ME_CHECKBOX)
    
    def is_remember_me_checked(self) -> bool:
        """Check if remember me checkbox is checked."""
        return self.get_attribute(self.REMEMBER_ME_CHECKBOX, "checked") == "true"