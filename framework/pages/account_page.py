"""
Account page object for Salesforce account management.
"""
import allure
from framework.base_page import BasePage
from framework.locators import SalesforceLocators, LocatorStrategy

class AccountPage(BasePage):
    """Page object for Salesforce account functionality."""
    
    def __init__(self, page):
        super().__init__(page)
        self.locators = SalesforceLocators.ACCOUNT
    
    @allure.step("Navigate to accounts page")
    def navigate_to_accounts(self) -> None:
        """Navigate to the accounts page."""
        # This would typically involve navigation through the app launcher
        # For now, we'll assume we're already on the accounts page
        self.wait_for_accounts_page_elements()
    
    @allure.step("Wait for accounts page elements to load")
    def wait_for_accounts_page_elements(self) -> None:
        """Wait for essential accounts page elements to be visible."""
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "new_button"))
    
    @allure.step("Click new account button")
    def click_new_account(self) -> None:
        """Click the new account button."""
        self.click_element(LocatorStrategy.get_locator(self.locators, "new_button"))
        self.wait_for_account_form()
    
    @allure.step("Wait for account form to load")
    def wait_for_account_form(self) -> None:
        """Wait for the account creation form to load."""
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "account_name"))
    
    @allure.step("Enter account name: {account_name}")
    def enter_account_name(self, account_name: str) -> None:
        """Enter account name in the form."""
        self.fill_text(LocatorStrategy.get_locator(self.locators, "account_name"), account_name)
    
    @allure.step("Select account type: {account_type}")
    def select_account_type(self, account_type: str) -> None:
        """Select account type from dropdown."""
        try:
            self.select_dropdown_option(LocatorStrategy.get_locator(self.locators, "account_type"), account_type)
        except Exception as e:
            self.logger.warning(f"Account type dropdown not found or not selectable: {str(e)}")
    
    @allure.step("Select industry: {industry}")
    def select_industry(self, industry: str) -> None:
        """Select industry from dropdown."""
        try:
            self.select_dropdown_option(LocatorStrategy.get_locator(self.locators, "industry"), industry)
        except Exception as e:
            self.logger.warning(f"Industry dropdown not found or not selectable: {str(e)}")
    
    @allure.step("Enter phone number: {phone}")
    def enter_phone(self, phone: str) -> None:
        """Enter phone number in the form."""
        try:
            self.fill_text(LocatorStrategy.get_locator(self.locators, "phone"), phone)
        except Exception as e:
            self.logger.warning(f"Phone field not found: {str(e)}")
    
    @allure.step("Enter website: {website}")
    def enter_website(self, website: str) -> None:
        """Enter website URL in the form."""
        try:
            self.fill_text(LocatorStrategy.get_locator(self.locators, "website"), website)
        except Exception as e:
            self.logger.warning(f"Website field not found: {str(e)}")
    
    @allure.step("Click save button")
    def click_save(self) -> None:
        """Click the save button to create the account."""
        self.click_element(LocatorStrategy.get_locator(self.locators, "save_button"))
        self.wait_for_save_completion()
    
    @allure.step("Wait for save completion")
    def wait_for_save_completion(self) -> None:
        """Wait for the save operation to complete."""
        try:
            # Wait for either success (redirect to account detail) or error message
            self.page.wait_for_function(
                "() => window.location.href.includes('Account') || document.querySelector('.slds-notify--error, .error')",
                timeout=30000
            )
        except Exception as e:
            self.logger.warning(f"Save completion timeout: {str(e)}")
    
    @allure.step("Click cancel button")
    def click_cancel(self) -> None:
        """Click the cancel button to discard changes."""
        self.click_element(LocatorStrategy.get_locator(self.locators, "cancel_button"))
    
    @allure.step("Create new account with details")
    def create_account(self, account_data: dict) -> None:
        """Create a new account with provided data."""
        self.click_new_account()
        
        # Fill required fields
        if "name" in account_data:
            self.enter_account_name(account_data["name"])
        
        # Fill optional fields
        if "type" in account_data:
            self.select_account_type(account_data["type"])
        
        if "industry" in account_data:
            self.select_industry(account_data["industry"])
        
        if "phone" in account_data:
            self.enter_phone(account_data["phone"])
        
        if "website" in account_data:
            self.enter_website(account_data["website"])
        
        self.click_save()
    
    @allure.step("Verify account creation success")
    def is_account_created_successfully(self) -> bool:
        """Check if account was created successfully."""
        try:
            # Check if we're on the account detail page
            current_url = self.get_current_url()
            return "Account" in current_url and "view" in current_url
        except:
            return False
    
    @allure.step("Get account name from header")
    def get_account_name_from_header(self) -> str:
        """Get the account name from the page header."""
        try:
            return self.get_text(LocatorStrategy.get_locator(self.locators, "account_name_header"))
        except Exception as e:
            self.logger.warning(f"Could not get account name from header: {str(e)}")
            return ""
    
    @allure.step("Verify account form elements")
    def verify_account_form_elements(self) -> bool:
        """Verify that all essential account form elements are present."""
        try:
            elements_to_check = ["account_name", "save_button"]
            for element in elements_to_check:
                if not self.is_element_present(LocatorStrategy.get_locator(self.locators, element)):
                    self.logger.error(f"Account form element not found: {element}")
                    return False
            return True
        except Exception as e:
            self.logger.error(f"Error verifying account form elements: {str(e)}")
            return False
    
    @allure.step("Get error message")
    def get_error_message(self) -> str:
        """Get any error message displayed on the page."""
        try:
            error_locators = LocatorStrategy.get_all_locators(SalesforceLocators.COMMON, "error_message")
            for locator in error_locators:
                if self.is_element_visible(locator, timeout=5000):
                    return self.get_text(locator)
            return ""
        except:
            return ""
    
    @allure.step("Check if error message is displayed")
    def is_error_displayed(self) -> bool:
        """Check if an error message is displayed."""
        error_message = self.get_error_message()
        return bool(error_message.strip())
