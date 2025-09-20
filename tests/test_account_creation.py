"""
Test cases for Salesforce account creation functionality.
"""
import pytest
import allure
from framework.pages import AccountPage
from framework.test_data import test_data_manager

@allure.feature("Account Management")
@allure.story("Account Creation")
class TestAccountCreation:
    """Test class for Salesforce account creation functionality."""
    
    @pytest.fixture(autouse=True)
    def setup(self, page, test_data):
        """Setup for each test."""
        self.account_page = AccountPage(page)
        self.test_data = test_data
        self.account_data = test_data_manager.generate_account_data(5)
    
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test successful account creation with all fields")
    @pytest.mark.smoke
    @pytest.mark.account
    @pytest.mark.parametrize("account_data", test_data_manager.generate_account_data(3))
    def test_successful_account_creation(self, page, account_data):
        """Test successful account creation with all fields."""
        with allure.step("Navigate to accounts page"):
            # Assuming we're already logged in and on the accounts page
            self.account_page.navigate_to_accounts()
        
        with allure.step("Verify account form elements"):
            assert self.account_page.verify_account_form_elements(), "Account form elements not found"
        
        with allure.step("Create new account with all details"):
            self.account_page.create_account(account_data)
        
        with allure.step("Verify account creation success"):
            assert self.account_page.is_account_created_successfully(), "Account was not created successfully"
            self.account_page.capture_screenshot("account_created_successfully")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test account creation with only required fields")
    @pytest.mark.regression
    @pytest.mark.account
    def test_account_creation_required_fields_only(self, page):
        """Test account creation with only required fields."""
        with allure.step("Navigate to accounts page"):
            self.account_page.navigate_to_accounts()
        
        with allure.step("Create account with only name"):
            minimal_account_data = {
                "name": f"Test Account {test_data_manager.fake.random_int(min=1000, max=9999)}"
            }
            self.account_page.create_account(minimal_account_data)
        
        with allure.step("Verify account creation success"):
            assert self.account_page.is_account_created_successfully(), "Account should be created with only required fields"
            self.account_page.capture_screenshot("minimal_account_created")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test account creation with invalid data")
    @pytest.mark.regression
    @pytest.mark.account
    def test_account_creation_invalid_data(self, page):
        """Test account creation with invalid data."""
        with allure.step("Navigate to accounts page"):
            self.account_page.navigate_to_accounts()
        
        with allure.step("Attempt to create account with empty name"):
            invalid_account_data = {
                "name": "",
                "type": "Customer",
                "industry": "Technology"
            }
            self.account_page.create_account(invalid_account_data)
        
        with allure.step("Verify error message is displayed"):
            assert self.account_page.is_error_displayed(), "Error message should be displayed for invalid data"
            error_message = self.account_page.get_error_message()
            assert error_message, "Error message should not be empty"
            self.account_page.capture_screenshot("account_creation_error")
    
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test account form validation")
    @pytest.mark.regression
    @pytest.mark.account
    def test_account_form_validation(self, page):
        """Test account form field validation."""
        with allure.step("Navigate to accounts page"):
            self.account_page.navigate_to_accounts()
        
        with allure.step("Click new account button"):
            self.account_page.click_new_account()
        
        with allure.step("Verify form elements are present"):
            assert self.account_page.verify_account_form_elements(), "Account form elements should be present"
            self.account_page.capture_screenshot("account_form_validation")
    
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test account creation cancellation")
    @pytest.mark.regression
    @pytest.mark.account
    def test_account_creation_cancellation(self, page):
        """Test canceling account creation."""
        with allure.step("Navigate to accounts page"):
            self.account_page.navigate_to_accounts()
        
        with allure.step("Start account creation"):
            self.account_page.click_new_account()
        
        with allure.step("Fill some data and cancel"):
            test_account_data = {
                "name": f"Cancel Test Account {test_data_manager.fake.random_int(min=1000, max=9999)}"
            }
            self.account_page.enter_account_name(test_account_data["name"])
            self.account_page.click_cancel()
            self.account_page.capture_screenshot("account_creation_cancelled")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test account creation with different account types")
    @pytest.mark.regression
    @pytest.mark.account
    @pytest.mark.parametrize("account_type", ["Customer", "Prospect", "Partner", "Competitor"])
    def test_account_creation_different_types(self, page, account_type):
        """Test account creation with different account types."""
        with allure.step("Navigate to accounts page"):
            self.account_page.navigate_to_accounts()
        
        with allure.step(f"Create account with type: {account_type}"):
            account_data = {
                "name": f"Test {account_type} Account {test_data_manager.fake.random_int(min=1000, max=9999)}",
                "type": account_type,
                "industry": "Technology"
            }
            self.account_page.create_account(account_data)
        
        with allure.step("Verify account creation success"):
            assert self.account_page.is_account_created_successfully(), f"Account with type {account_type} should be created successfully"
            self.account_page.capture_screenshot(f"account_type_{account_type.lower()}_created")
    
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test account creation with different industries")
    @pytest.mark.regression
    @pytest.mark.account
    @pytest.mark.parametrize("industry", ["Technology", "Healthcare", "Finance", "Manufacturing", "Retail"])
    def test_account_creation_different_industries(self, page, industry):
        """Test account creation with different industries."""
        with allure.step("Navigate to accounts page"):
            self.account_page.navigate_to_accounts()
        
        with allure.step(f"Create account with industry: {industry}"):
            account_data = {
                "name": f"Test {industry} Account {test_data_manager.fake.random_int(min=1000, max=9999)}",
                "type": "Customer",
                "industry": industry
            }
            self.account_page.create_account(account_data)
        
        with allure.step("Verify account creation success"):
            assert self.account_page.is_account_created_successfully(), f"Account with industry {industry} should be created successfully"
            self.account_page.capture_screenshot(f"account_industry_{industry.lower()}_created")
