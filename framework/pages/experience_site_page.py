"""
Experience Site page object for Salesforce Experience Cloud login.
"""
import allure
from framework.base_page import BasePage
from framework.locators import SalesforceLocators, LocatorStrategy

class ExperienceSitePage(BasePage):
    """Page object for Salesforce Experience Site functionality."""
    
    def __init__(self, page):
        super().__init__(page)
        self.locators = SalesforceLocators.EXPERIENCE_SITE
    
    @allure.step("Navigate to experience site")
    def navigate_to_experience_site(self, url: str) -> None:
        """Navigate to the Experience Site."""
        self.navigate_to(url)
        self.wait_for_experience_site_elements()
    
    @allure.step("Wait for experience site elements to load")
    def wait_for_experience_site_elements(self) -> None:
        """Wait for essential experience site elements to be visible."""
        # Wait for either login link or login form
        try:
            self.wait_for_element(LocatorStrategy.get_locator(self.locators, "login_link"), timeout=10000)
        except:
            # If login link is not found, assume we're already on login page
            self.wait_for_login_form()
    
    @allure.step("Wait for login form to load")
    def wait_for_login_form(self) -> None:
        """Wait for the login form to load."""
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "username"))
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "password"))
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "login_button"))
    
    @allure.step("Click login link")
    def click_login_link(self) -> None:
        """Click the login link to access the login form."""
        try:
            self.click_element(LocatorStrategy.get_locator(self.locators, "login_link"))
            self.wait_for_login_form()
        except Exception as e:
            self.logger.warning(f"Login link not found, assuming already on login page: {str(e)}")
    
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
    
    @allure.step("Login with contact credentials: {username}")
    def login_with_contact_credentials(self, username: str, password: str) -> None:
        """Perform complete login process with contact credentials."""
        # First try to click login link if available
        self.click_login_link()
        
        # Then perform login
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        self.wait_for_login_completion()
    
    @allure.step("Wait for login completion")
    def wait_for_login_completion(self) -> None:
        """Wait for login process to complete."""
        try:
            # Wait for either success (redirect to main site) or error message
            self.page.wait_for_function(
                "() => !window.location.href.includes('login') || document.querySelector('.error, .login-error')",
                timeout=30000
            )
        except Exception as e:
            self.logger.warning(f"Login completion timeout: {str(e)}")
    
    @allure.step("Check if login was successful")
    def is_login_successful(self) -> bool:
        """Check if login was successful by looking for user profile elements."""
        try:
            # Check if we can find profile dropdown or user menu
            profile_locators = LocatorStrategy.get_all_locators(self.locators, "profile_dropdown")
            for locator in profile_locators:
                if self.is_element_visible(locator, timeout=5000):
                    return True
            
            # Alternative check: if we're not on login page anymore
            current_url = self.get_current_url()
            return "login" not in current_url.lower()
        except:
            return False
    
    @allure.step("Get login error message")
    def get_error_message(self) -> str:
        """Get any error message displayed on the login page."""
        try:
            # Look for common error message patterns
            error_selectors = [
                ".error",
                ".login-error",
                ".alert-danger",
                "[data-testid='error-message']"
            ]
            
            for selector in error_selectors:
                if self.is_element_visible(selector, timeout=5000):
                    return self.get_text(selector)
            return ""
        except:
            return ""
    
    @allure.step("Check if error message is displayed")
    def is_error_displayed(self) -> bool:
        """Check if an error message is displayed on the login page."""
        error_message = self.get_error_message()
        return bool(error_message.strip())
    
    @allure.step("Click profile dropdown")
    def click_profile_dropdown(self) -> None:
        """Click the user profile dropdown."""
        try:
            self.click_element(LocatorStrategy.get_locator(self.locators, "profile_dropdown"))
        except Exception as e:
            self.logger.warning(f"Profile dropdown not found: {str(e)}")
    
    @allure.step("Click logout link")
    def click_logout(self) -> None:
        """Click the logout link."""
        try:
            # First try to open profile dropdown
            self.click_profile_dropdown()
            # Then click logout
            self.click_element(LocatorStrategy.get_locator(self.locators, "logout_link"))
        except Exception as e:
            self.logger.warning(f"Logout link not found: {str(e)}")
    
    @allure.step("Verify experience site login elements")
    def verify_login_elements(self) -> bool:
        """Verify that all essential login elements are present."""
        try:
            elements_to_check = ["username", "password", "login_button"]
            for element in elements_to_check:
                if not self.is_element_present(LocatorStrategy.get_locator(self.locators, element)):
                    self.logger.error(f"Login element not found: {element}")
                    return False
            return True
        except Exception as e:
            self.logger.error(f"Error verifying login elements: {str(e)}")
            return False
    
    @allure.step("Get current page title")
    def get_page_title(self) -> str:
        """Get the current page title."""
        return super().get_page_title()
    
    @allure.step("Check if user is logged in")
    def is_user_logged_in(self) -> bool:
        """Check if user is currently logged in to the experience site."""
        try:
            # Look for user-specific elements that indicate login
            user_indicators = [
                ".user-menu",
                ".profile-dropdown",
                "[data-testid='user-menu']",
                ".logged-in-user"
            ]
            
            for indicator in user_indicators:
                if self.is_element_visible(indicator, timeout=5000):
                    return True
            
            return False
        except:
            return False
