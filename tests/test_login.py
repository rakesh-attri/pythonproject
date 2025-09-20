"""
Test cases for Salesforce login functionality.
"""
import pytest
import allure
from framework.pages import LoginPage
from framework.test_data import test_data_manager

@allure.feature("Login Functionality")
@allure.story("Salesforce Login")
class TestLogin:
    """Test class for Salesforce login functionality."""
    
    @pytest.fixture(autouse=True)
    def setup(self, page, test_data):
        """Setup for each test."""
        self.login_page = LoginPage(page)
        self.test_data = test_data
        self.login_credentials = test_data_manager.get_login_credentials()
    
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test successful login with valid credentials")
    @pytest.mark.smoke
    @pytest.mark.login
    def test_successful_login(self, page):
        """Test successful login with valid credentials."""
        with allure.step("Navigate to login page"):
            self.login_page.navigate_to_login(self.test_data["salesforce_url"])
        
        with allure.step("Verify login page elements"):
            assert self.login_page.verify_login_page_elements(), "Login page elements not found"
        
        with allure.step("Perform login with valid credentials"):
            valid_credentials = next(cred for cred in self.login_credentials if cred["description"] == "Valid credentials")
            self.login_page.login(valid_credentials["username"], valid_credentials["password"])
        
        with allure.step("Verify successful login"):
            assert self.login_page.is_login_successful(), "Login was not successful"
            self.login_page.capture_screenshot("successful_login")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test login with invalid credentials")
    @pytest.mark.regression
    @pytest.mark.login
    def test_invalid_credentials_login(self, page):
        """Test login with invalid credentials."""
        with allure.step("Navigate to login page"):
            self.login_page.navigate_to_login(self.test_data["salesforce_url"])
        
        with allure.step("Perform login with invalid credentials"):
            invalid_credentials = next(cred for cred in self.login_credentials if cred["description"] == "Invalid credentials")
            self.login_page.login(invalid_credentials["username"], invalid_credentials["password"])
        
        with allure.step("Verify error message is displayed"):
            assert self.login_page.is_error_displayed(), "Error message should be displayed for invalid credentials"
            error_message = self.login_page.get_error_message()
            assert error_message, "Error message should not be empty"
            self.login_page.capture_screenshot("invalid_credentials_error")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test login with empty username")
    @pytest.mark.regression
    @pytest.mark.login
    def test_empty_username_login(self, page):
        """Test login with empty username."""
        with allure.step("Navigate to login page"):
            self.login_page.navigate_to_login(self.test_data["salesforce_url"])
        
        with allure.step("Perform login with empty username"):
            empty_username_credentials = next(cred for cred in self.login_credentials if cred["description"] == "Empty username")
            self.login_page.login(empty_username_credentials["username"], empty_username_credentials["password"])
        
        with allure.step("Verify error message is displayed"):
            assert self.login_page.is_error_displayed(), "Error message should be displayed for empty username"
            self.login_page.capture_screenshot("empty_username_error")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test login with empty password")
    @pytest.mark.regression
    @pytest.mark.login
    def test_empty_password_login(self, page):
        """Test login with empty password."""
        with allure.step("Navigate to login page"):
            self.login_page.navigate_to_login(self.test_data["salesforce_url"])
        
        with allure.step("Perform login with empty password"):
            empty_password_credentials = next(cred for cred in self.login_credentials if cred["description"] == "Empty password")
            self.login_page.login(empty_password_credentials["username"], empty_password_credentials["password"])
        
        with allure.step("Verify error message is displayed"):
            assert self.login_page.is_error_displayed(), "Error message should be displayed for empty password"
            self.login_page.capture_screenshot("empty_password_error")
    
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test remember me functionality")
    @pytest.mark.regression
    @pytest.mark.login
    def test_remember_me_functionality(self, page):
        """Test remember me checkbox functionality."""
        with allure.step("Navigate to login page"):
            self.login_page.navigate_to_login(self.test_data["salesforce_url"])
        
        with allure.step("Click remember me checkbox"):
            self.login_page.click_remember_me()
            self.login_page.capture_screenshot("remember_me_clicked")
    
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test forgot password link")
    @pytest.mark.regression
    @pytest.mark.login
    def test_forgot_password_link(self, page):
        """Test forgot password link functionality."""
        with allure.step("Navigate to login page"):
            self.login_page.navigate_to_login(self.test_data["salesforce_url"])
        
        with allure.step("Click forgot password link"):
            self.login_page.click_forgot_password()
            self.login_page.capture_screenshot("forgot_password_clicked")
    
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test login page elements visibility")
    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_page_elements_visibility(self, page):
        """Test that all login page elements are visible."""
        with allure.step("Navigate to login page"):
            self.login_page.navigate_to_login(self.test_data["salesforce_url"])
        
        with allure.step("Verify all login page elements are present and visible"):
            assert self.login_page.verify_login_page_elements(), "All login page elements should be visible"
            self.login_page.capture_screenshot("login_page_elements")
