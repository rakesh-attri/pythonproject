"""
Contact page object for Salesforce contact management.
"""
import allure
from framework.base_page import BasePage
from framework.locators import SalesforceLocators, LocatorStrategy

class ContactPage(BasePage):
    """Page object for Salesforce contact functionality."""
    
    def __init__(self, page):
        super().__init__(page)
        self.locators = SalesforceLocators.CONTACT
    
    @allure.step("Navigate to contacts page")
    def navigate_to_contacts(self) -> None:
        """Navigate to the contacts page."""
        # This would typically involve navigation through the app launcher
        # For now, we'll assume we're already on the contacts page
        self.wait_for_contacts_page_elements()
    
    @allure.step("Wait for contacts page elements to load")
    def wait_for_contacts_page_elements(self) -> None:
        """Wait for essential contacts page elements to be visible."""
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "new_button"))
    
    @allure.step("Click new contact button")
    def click_new_contact(self) -> None:
        """Click the new contact button."""
        self.click_element(LocatorStrategy.get_locator(self.locators, "new_button"))
        self.wait_for_contact_form()
    
    @allure.step("Wait for contact form to load")
    def wait_for_contact_form(self) -> None:
        """Wait for the contact creation form to load."""
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "first_name"))
        self.wait_for_element(LocatorStrategy.get_locator(self.locators, "last_name"))
    
    @allure.step("Enter first name: {first_name}")
    def enter_first_name(self, first_name: str) -> None:
        """Enter first name in the form."""
        self.fill_text(LocatorStrategy.get_locator(self.locators, "first_name"), first_name)
    
    @allure.step("Enter last name: {last_name}")
    def enter_last_name(self, last_name: str) -> None:
        """Enter last name in the form."""
        self.fill_text(LocatorStrategy.get_locator(self.locators, "last_name"), last_name)
    
    @allure.step("Enter email: {email}")
    def enter_email(self, email: str) -> None:
        """Enter email address in the form."""
        try:
            self.fill_text(LocatorStrategy.get_locator(self.locators, "email"), email)
        except Exception as e:
            self.logger.warning(f"Email field not found: {str(e)}")
    
    @allure.step("Enter phone: {phone}")
    def enter_phone(self, phone: str) -> None:
        """Enter phone number in the form."""
        try:
            self.fill_text(LocatorStrategy.get_locator(self.locators, "phone"), phone)
        except Exception as e:
            self.logger.warning(f"Phone field not found: {str(e)}")
    
    @allure.step("Enter account name: {account_name}")
    def enter_account_name(self, account_name: str) -> None:
        """Enter account name in the form."""
        try:
            self.fill_text(LocatorStrategy.get_locator(self.locators, "account_name"), account_name)
        except Exception as e:
            self.logger.warning(f"Account name field not found: {str(e)}")
    
    @allure.step("Enter title: {title}")
    def enter_title(self, title: str) -> None:
        """Enter job title in the form."""
        try:
            self.fill_text(LocatorStrategy.get_locator(self.locators, "title"), title)
        except Exception as e:
            self.logger.warning(f"Title field not found: {str(e)}")
    
    @allure.step("Enter department: {department}")
    def enter_department(self, department: str) -> None:
        """Enter department in the form."""
        try:
            self.fill_text(LocatorStrategy.get_locator(self.locators, "department"), department)
        except Exception as e:
            self.logger.warning(f"Department field not found: {str(e)}")
    
    @allure.step("Click save button")
    def click_save(self) -> None:
        """Click the save button to create the contact."""
        self.click_element(LocatorStrategy.get_locator(self.locators, "save_button"))
        self.wait_for_save_completion()
    
    @allure.step("Wait for save completion")
    def wait_for_save_completion(self) -> None:
        """Wait for the save operation to complete."""
        try:
            # Wait for either success (redirect to contact detail) or error message
            self.page.wait_for_function(
                "() => window.location.href.includes('Contact') || document.querySelector('.slds-notify--error, .error')",
                timeout=30000
            )
        except Exception as e:
            self.logger.warning(f"Save completion timeout: {str(e)}")
    
    @allure.step("Click cancel button")
    def click_cancel(self) -> None:
        """Click the cancel button to discard changes."""
        self.click_element(LocatorStrategy.get_locator(self.locators, "cancel_button"))
    
    @allure.step("Create new contact with details")
    def create_contact(self, contact_data: dict) -> None:
        """Create a new contact with provided data."""
        self.click_new_contact()
        
        # Fill required fields
        if "first_name" in contact_data:
            self.enter_first_name(contact_data["first_name"])
        
        if "last_name" in contact_data:
            self.enter_last_name(contact_data["last_name"])
        
        # Fill optional fields
        if "email" in contact_data:
            self.enter_email(contact_data["email"])
        
        if "phone" in contact_data:
            self.enter_phone(contact_data["phone"])
        
        if "account_name" in contact_data:
            self.enter_account_name(contact_data["account_name"])
        
        if "title" in contact_data:
            self.enter_title(contact_data["title"])
        
        if "department" in contact_data:
            self.enter_department(contact_data["department"])
        
        self.click_save()
    
    @allure.step("Verify contact creation success")
    def is_contact_created_successfully(self) -> bool:
        """Check if contact was created successfully."""
        try:
            # Check if we're on the contact detail page
            current_url = self.get_current_url()
            return "Contact" in current_url and "view" in current_url
        except:
            return False
    
    @allure.step("Get contact name from header")
    def get_contact_name_from_header(self) -> str:
        """Get the contact name from the page header."""
        try:
            return self.get_text(LocatorStrategy.get_locator(self.locators, "contact_name_header"))
        except Exception as e:
            self.logger.warning(f"Could not get contact name from header: {str(e)}")
            return ""
    
    @allure.step("Verify contact form elements")
    def verify_contact_form_elements(self) -> bool:
        """Verify that all essential contact form elements are present."""
        try:
            elements_to_check = ["first_name", "last_name", "save_button"]
            for element in elements_to_check:
                if not self.is_element_present(LocatorStrategy.get_locator(self.locators, element)):
                    self.logger.error(f"Contact form element not found: {element}")
                    return False
            return True
        except Exception as e:
            self.logger.error(f"Error verifying contact form elements: {str(e)}")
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
