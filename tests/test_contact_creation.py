"""
Test cases for Salesforce contact creation functionality.
"""
import pytest
import allure
from framework.pages import ContactPage
from framework.test_data import test_data_manager

@allure.feature("Contact Management")
@allure.story("Contact Creation")
class TestContactCreation:
    """Test class for Salesforce contact creation functionality."""
    
    @pytest.fixture(autouse=True)
    def setup(self, page, test_data):
        """Setup for each test."""
        self.contact_page = ContactPage(page)
        self.test_data = test_data
        self.contact_data = test_data_manager.generate_contact_data(5)
    
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test successful contact creation with all fields")
    @pytest.mark.smoke
    @pytest.mark.contact
    @pytest.mark.parametrize("contact_data", test_data_manager.generate_contact_data(3))
    def test_successful_contact_creation(self, page, contact_data):
        """Test successful contact creation with all fields."""
        with allure.step("Navigate to contacts page"):
            # Assuming we're already logged in and on the contacts page
            self.contact_page.navigate_to_contacts()
        
        with allure.step("Verify contact form elements"):
            assert self.contact_page.verify_contact_form_elements(), "Contact form elements not found"
        
        with allure.step("Create new contact with all details"):
            self.contact_page.create_contact(contact_data)
        
        with allure.step("Verify contact creation success"):
            assert self.contact_page.is_contact_created_successfully(), "Contact was not created successfully"
            self.contact_page.capture_screenshot("contact_created_successfully")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test contact creation with only required fields")
    @pytest.mark.regression
    @pytest.mark.contact
    def test_contact_creation_required_fields_only(self, page):
        """Test contact creation with only required fields."""
        with allure.step("Navigate to contacts page"):
            self.contact_page.navigate_to_contacts()
        
        with allure.step("Create contact with only first and last name"):
            minimal_contact_data = {
                "first_name": test_data_manager.fake.first_name(),
                "last_name": test_data_manager.fake.last_name()
            }
            self.contact_page.create_contact(minimal_contact_data)
        
        with allure.step("Verify contact creation success"):
            assert self.contact_page.is_contact_created_successfully(), "Contact should be created with only required fields"
            self.contact_page.capture_screenshot("minimal_contact_created")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test contact creation with invalid data")
    @pytest.mark.regression
    @pytest.mark.contact
    def test_contact_creation_invalid_data(self, page):
        """Test contact creation with invalid data."""
        with allure.step("Navigate to contacts page"):
            self.contact_page.navigate_to_contacts()
        
        with allure.step("Attempt to create contact with empty last name"):
            invalid_contact_data = {
                "first_name": test_data_manager.fake.first_name(),
                "last_name": "",
                "email": "invalid-email"
            }
            self.contact_page.create_contact(invalid_contact_data)
        
        with allure.step("Verify error message is displayed"):
            assert self.contact_page.is_error_displayed(), "Error message should be displayed for invalid data"
            error_message = self.contact_page.get_error_message()
            assert error_message, "Error message should not be empty"
            self.contact_page.capture_screenshot("contact_creation_error")
    
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test contact form validation")
    @pytest.mark.regression
    @pytest.mark.contact
    def test_contact_form_validation(self, page):
        """Test contact form field validation."""
        with allure.step("Navigate to contacts page"):
            self.contact_page.navigate_to_contacts()
        
        with allure.step("Click new contact button"):
            self.contact_page.click_new_contact()
        
        with allure.step("Verify form elements are present"):
            assert self.contact_page.verify_contact_form_elements(), "Contact form elements should be present"
            self.contact_page.capture_screenshot("contact_form_validation")
    
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test contact creation cancellation")
    @pytest.mark.regression
    @pytest.mark.contact
    def test_contact_creation_cancellation(self, page):
        """Test canceling contact creation."""
        with allure.step("Navigate to contacts page"):
            self.contact_page.navigate_to_contacts()
        
        with allure.step("Start contact creation"):
            self.contact_page.click_new_contact()
        
        with allure.step("Fill some data and cancel"):
            test_contact_data = {
                "first_name": test_data_manager.fake.first_name(),
                "last_name": test_data_manager.fake.last_name()
            }
            self.contact_page.enter_first_name(test_contact_data["first_name"])
            self.contact_page.enter_last_name(test_contact_data["last_name"])
            self.contact_page.click_cancel()
            self.contact_page.capture_screenshot("contact_creation_cancelled")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test contact creation with different departments")
    @pytest.mark.regression
    @pytest.mark.contact
    @pytest.mark.parametrize("department", ["Sales", "Marketing", "Engineering", "Support", "Finance", "HR", "Operations", "IT"])
    def test_contact_creation_different_departments(self, page, department):
        """Test contact creation with different departments."""
        with allure.step("Navigate to contacts page"):
            self.contact_page.navigate_to_contacts()
        
        with allure.step(f"Create contact with department: {department}"):
            contact_data = {
                "first_name": test_data_manager.fake.first_name(),
                "last_name": test_data_manager.fake.last_name(),
                "email": test_data_manager.fake.email(),
                "department": department,
                "title": f"{department} Manager"
            }
            self.contact_page.create_contact(contact_data)
        
        with allure.step("Verify contact creation success"):
            assert self.contact_page.is_contact_created_successfully(), f"Contact with department {department} should be created successfully"
            self.contact_page.capture_screenshot(f"contact_department_{department.lower()}_created")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test contact creation with email validation")
    @pytest.mark.regression
    @pytest.mark.contact
    def test_contact_creation_email_validation(self, page):
        """Test contact creation with email validation."""
        with allure.step("Navigate to contacts page"):
            self.contact_page.navigate_to_contacts()
        
        with allure.step("Create contact with valid email"):
            valid_email_contact = {
                "first_name": test_data_manager.fake.first_name(),
                "last_name": test_data_manager.fake.last_name(),
                "email": test_data_manager.fake.email()
            }
            self.contact_page.create_contact(valid_email_contact)
        
        with allure.step("Verify contact creation success"):
            assert self.contact_page.is_contact_created_successfully(), "Contact with valid email should be created successfully"
            self.contact_page.capture_screenshot("contact_valid_email_created")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test contact creation with phone number")
    @pytest.mark.regression
    @pytest.mark.contact
    def test_contact_creation_with_phone(self, page):
        """Test contact creation with phone number."""
        with allure.step("Navigate to contacts page"):
            self.contact_page.navigate_to_contacts()
        
        with allure.step("Create contact with phone number"):
            contact_with_phone = {
                "first_name": test_data_manager.fake.first_name(),
                "last_name": test_data_manager.fake.last_name(),
                "email": test_data_manager.fake.email(),
                "phone": test_data_manager.fake.phone_number()
            }
            self.contact_page.create_contact(contact_with_phone)
        
        with allure.step("Verify contact creation success"):
            assert self.contact_page.is_contact_created_successfully(), "Contact with phone number should be created successfully"
            self.contact_page.capture_screenshot("contact_with_phone_created")
