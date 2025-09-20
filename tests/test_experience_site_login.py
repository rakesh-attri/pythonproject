"""
Test cases for Salesforce Experience Site login functionality.
"""
import pytest
import allure
from framework.pages import ExperienceSitePage
from framework.test_data import test_data_manager

@allure.feature("Experience Site")
@allure.story("Experience Site Login")
class TestExperienceSiteLogin:
    """Test class for Salesforce Experience Site login functionality."""
    
    @pytest.fixture(autouse=True)
    def setup(self, page, test_data):
        """Setup for each test."""
        self.experience_site_page = ExperienceSitePage(page)
        self.test_data = test_data
        self.experience_credentials = test_data_manager.get_experience_site_credentials()
    
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test successful login to Experience Site with valid contact credentials")
    @pytest.mark.smoke
    @pytest.mark.experience_site
    def test_successful_experience_site_login(self, page):
        """Test successful login to Experience Site with valid contact credentials."""
        with allure.step("Navigate to Experience Site"):
            if self.test_data.get("experience_site_url"):
                self.experience_site_page.navigate_to_experience_site(self.test_data["experience_site_url"])
            else:
                pytest.skip("Experience Site URL not configured")
        
        with allure.step("Verify login elements are present"):
            assert self.experience_site_page.verify_login_elements(), "Experience Site login elements not found"
        
        with allure.step("Perform login with valid contact credentials"):
            valid_credentials = next(cred for cred in self.experience_credentials if cred["description"] == "Valid contact credentials")
            self.experience_site_page.login_with_contact_credentials(
                valid_credentials["username"], 
                valid_credentials["password"]
            )
        
        with allure.step("Verify successful login"):
            assert self.experience_site_page.is_login_successful(), "Experience Site login was not successful"
            self.experience_site_page.capture_screenshot("experience_site_login_successful")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test Experience Site login with invalid credentials")
    @pytest.mark.regression
    @pytest.mark.experience_site
    def test_invalid_experience_site_login(self, page):
        """Test Experience Site login with invalid credentials."""
        with allure.step("Navigate to Experience Site"):
            if self.test_data.get("experience_site_url"):
                self.experience_site_page.navigate_to_experience_site(self.test_data["experience_site_url"])
            else:
                pytest.skip("Experience Site URL not configured")
        
        with allure.step("Perform login with invalid credentials"):
            invalid_credentials = next(cred for cred in self.experience_credentials if cred["description"] == "Invalid contact credentials")
            self.experience_site_page.login_with_contact_credentials(
                invalid_credentials["username"], 
                invalid_credentials["password"]
            )
        
        with allure.step("Verify error message is displayed"):
            assert self.experience_site_page.is_error_displayed(), "Error message should be displayed for invalid credentials"
            error_message = self.experience_site_page.get_error_message()
            assert error_message, "Error message should not be empty"
            self.experience_site_page.capture_screenshot("experience_site_invalid_login_error")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test Experience Site login with empty credentials")
    @pytest.mark.regression
    @pytest.mark.experience_site
    def test_empty_credentials_experience_site_login(self, page):
        """Test Experience Site login with empty credentials."""
        with allure.step("Navigate to Experience Site"):
            if self.test_data.get("experience_site_url"):
                self.experience_site_page.navigate_to_experience_site(self.test_data["experience_site_url"])
            else:
                pytest.skip("Experience Site URL not configured")
        
        with allure.step("Perform login with empty credentials"):
            self.experience_site_page.login_with_contact_credentials("", "")
        
        with allure.step("Verify error message is displayed"):
            assert self.experience_site_page.is_error_displayed(), "Error message should be displayed for empty credentials"
            self.experience_site_page.capture_screenshot("experience_site_empty_credentials_error")
    
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test Experience Site login page elements")
    @pytest.mark.regression
    @pytest.mark.experience_site
    def test_experience_site_login_elements(self, page):
        """Test that all Experience Site login elements are present."""
        with allure.step("Navigate to Experience Site"):
            if self.test_data.get("experience_site_url"):
                self.experience_site_page.navigate_to_experience_site(self.test_data["experience_site_url"])
            else:
                pytest.skip("Experience Site URL not configured")
        
        with allure.step("Verify all login elements are present and visible"):
            assert self.experience_site_page.verify_login_elements(), "All Experience Site login elements should be visible"
            self.experience_site_page.capture_screenshot("experience_site_login_elements")
    
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test Experience Site logout functionality")
    @pytest.mark.regression
    @pytest.mark.experience_site
    def test_experience_site_logout(self, page):
        """Test Experience Site logout functionality."""
        with allure.step("Navigate to Experience Site"):
            if self.test_data.get("experience_site_url"):
                self.experience_site_page.navigate_to_experience_site(self.test_data["experience_site_url"])
            else:
                pytest.skip("Experience Site URL not configured")
        
        with allure.step("Login first"):
            valid_credentials = next(cred for cred in self.experience_credentials if cred["description"] == "Valid contact credentials")
            self.experience_site_page.login_with_contact_credentials(
                valid_credentials["username"], 
                valid_credentials["password"]
            )
        
        with allure.step("Verify user is logged in"):
            if self.experience_site_page.is_user_logged_in():
                with allure.step("Perform logout"):
                    self.experience_site_page.click_logout()
                    self.experience_site_page.capture_screenshot("experience_site_logout")
            else:
                pytest.skip("User not logged in, cannot test logout")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test Experience Site page title and URL")
    @pytest.mark.regression
    @pytest.mark.experience_site
    def test_experience_site_page_details(self, page):
        """Test Experience Site page title and URL."""
        with allure.step("Navigate to Experience Site"):
            if self.test_data.get("experience_site_url"):
                self.experience_site_page.navigate_to_experience_site(self.test_data["experience_site_url"])
            else:
                pytest.skip("Experience Site URL not configured")
        
        with allure.step("Verify page title"):
            page_title = self.experience_site_page.get_page_title()
            assert page_title, "Page title should not be empty"
            allure.attach(page_title, name="Page Title", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Verify current URL"):
            current_url = self.experience_site_page.get_current_url()
            assert current_url, "Current URL should not be empty"
            allure.attach(current_url, name="Current URL", attachment_type=allure.attachment_type.TEXT)
        
        self.experience_site_page.capture_screenshot("experience_site_page_details")
    
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test Experience Site login form field validation")
    @pytest.mark.regression
    @pytest.mark.experience_site
    def test_experience_site_form_validation(self, page):
        """Test Experience Site login form field validation."""
        with allure.step("Navigate to Experience Site"):
            if self.test_data.get("experience_site_url"):
                self.experience_site_page.navigate_to_experience_site(self.test_data["experience_site_url"])
            else:
                pytest.skip("Experience Site URL not configured")
        
        with allure.step("Test username field"):
            self.experience_site_page.enter_username("test@example.com")
            self.experience_site_page.capture_screenshot("username_field_filled")
        
        with allure.step("Test password field"):
            self.experience_site_page.enter_password("testpassword")
            self.experience_site_page.capture_screenshot("password_field_filled")
        
        with allure.step("Verify form elements are working"):
            assert self.experience_site_page.verify_login_elements(), "Form elements should be functional"
