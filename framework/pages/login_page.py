"""
Login page object for Salesforce authentication.
"""
import allure
from framework.base_page import BasePage
from framework.locators import SalesforceLocators, LocatorStrategy

class LoginPage(BasePage):
    """Page object for Salesforce login functionality."""
    
    def __init__(self, page):
        super().__init__(page)
        self.locators = SalesforceLocators.LOGIN
    
    @allure.step("Navigate to Salesforce login page")
    def navigate_to_login(self, url: str) -> None:
        """Navigate to the Salesforce login page."""
        self.navigate_to(url)
        self.wait_for_login_elements()
    
    @allure.step("Wait for login page elements to load")
    def wait_for_login_elements(self) -> None:
        """Wait for essential login page elements to be visible."""
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "username"))
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "password"))
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "login_button"))
    
    @allure.step("Enter username: {username}")
    def enter_username(self, username: str) -> None:
        """Enter username in the login form."""
        self.fill_text(LocatorStrategy.get_locator(self.locators, "username"), username)
    
    @allure.step("Enter password")
    def enter_password(self, password: str) -> None:
        """Enter password in the login form."""
        self.fill_text(LocatorStrategy.get_locator(self.locators, "password"), password)
    
    @allure.step("Click login button")
    def click_login_button(self) -> None:
        """Click the login button."""
        self.click_element(LocatorStrategy.get_locator(self.locators, "login_button"))
    
    @allure.step("Login with credentials: {username}")
    def login(self, username: str, password: str) -> None:
        """Perform complete login process."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        self.wait_for_login_completion()
    
    @allure.step("Wait for login completion")
    def wait_for_login_completion(self) -> None:
        """Wait for login process to complete."""
        try:
            # Wait for either success (redirect to main app) or error message
            self.page.wait_for_function(
                "() => window.location.href.includes('lightning') || document.querySelector('.loginError, #error, .error')",
                timeout=30000
            )
        except Exception as e:
            self.logger.warning(f"Login completion timeout: {str(e)}")
    
    @allure.step("Check if login was successful")
    def is_login_successful(self) -> bool:
        """Check if login was successful by looking for main app elements."""
        try:
            # Check if we're redirected to the main Salesforce app
            current_url = self.get_current_url()
            return "lightning" in current_url or "salesforce.com" in current_url
        except:
            return False
    
    @allure.step("Get login error message")
    def get_error_message(self) -> str:
        """Get any error message displayed on the login page."""
        try:
            error_locators = LocatorStrategy.get_all_locators(self.locators, "error_message")
            for locator in error_locators:
                if self.is_element_visible(locator, timeout=5000):
                    return self.get_text(locator)
            return ""
        except:
            return ""
    
    @allure.step("Check if error message is displayed")
    def is_error_displayed(self) -> bool:
        """Check if an error message is displayed on the login page."""
        error_message = self.get_error_message()
        return bool(error_message.strip())
    
    @allure.step("Click remember me checkbox")
    def click_remember_me(self) -> None:
        """Click the remember me checkbox."""
        try:
            self.click_element(LocatorStrategy.get_locator(self.locators, "remember_me"))
        except Exception as e:
            self.logger.warning(f"Remember me checkbox not found or clickable: {str(e)}")
    
    @allure.step("Click forgot password link")
    def click_forgot_password(self) -> None:
        """Click the forgot password link."""
        try:
            self.click_element(LocatorStrategy.get_locator(self.locators, "forgot_password"))
        except Exception as e:
            self.logger.warning(f"Forgot password link not found: {str(e)}")
    
    @allure.step("Verify login page elements")
    def verify_login_page_elements(self) -> bool:
        """Verify that all essential login page elements are present."""
        try:
            elements_to_check = ["username", "password", "login_button"]
            for element in elements_to_check:
                if not self.is_element_present(LocatorStrategy.get_locator(self.locators, element)):
                    self.logger.error(f"Login page element not found: {element}")
                    return False
            return True
        except Exception as e:
            self.logger.error(f"Error verifying login page elements: {str(e)}")
            return False
