"""
Dynamic locators for Salesforce UI elements with fallback strategies.
"""
from typing import Dict, List

class SalesforceLocators:
    """Centralized locator management for Salesforce elements."""
    
    # Login Page Locators
    LOGIN = {
        "username": [
            "input[name='username']",
            "#username",
            "input[type='email']",
            "[data-testid='username']"
        ],
        "password": [
            "input[name='pw']",
            "#password",
            "input[type='password']",
            "[data-testid='password']"
        ],
        "login_button": [
            "input[name='Login']",
            "#Login",
            "button[type='submit']",
            "[data-testid='login-button']",
            "input[value='Log In']"
        ],
        "remember_me": [
            "input[name='rememberUn']",
            "#rememberUn",
            "[data-testid='remember-me']"
        ],
        "forgot_password": [
            "a[id='forgot_password_link']",
            "#forgot_password_link",
            "a[href*='forgot']"
        ],
        "error_message": [
            ".loginError",
            "#error",
            ".error",
            "[data-testid='error-message']"
        ]
    }
    
    # Main App Locators
    APP_LAUNCHER = {
        "app_launcher": [
            ".slds-icon-waffle",
            "[data-testid='app-launcher']",
            ".appLauncher"
        ],
        "search_apps": [
            "input[placeholder*='Search apps']",
            "[data-testid='app-search']",
            ".slds-input"
        ],
        "sales_app": [
            "a[data-label='Sales']",
            "[data-testid='sales-app']",
            "a[title='Sales']"
        ]
    }
    
    # Account Page Locators
    ACCOUNT = {
        "new_button": [
            "a[title='New']",
            "[data-testid='new-account']",
            "button[title='New']"
        ],
        "account_name": [
            "input[name='Name']",
            "#Name",
            "[data-testid='account-name']"
        ],
        "account_type": [
            "select[name='Type']",
            "#Type",
            "[data-testid='account-type']"
        ],
        "industry": [
            "select[name='Industry']",
            "#Industry",
            "[data-testid='industry']"
        ],
        "phone": [
            "input[name='Phone']",
            "#Phone",
            "[data-testid='phone']"
        ],
        "website": [
            "input[name='Website']",
            "#Website",
            "[data-testid='website']"
        ],
        "save_button": [
            "button[name='save']",
            "[data-testid='save-button']",
            "input[name='save']"
        ],
        "cancel_button": [
            "button[name='cancel']",
            "[data-testid='cancel-button']",
            "input[name='cancel']"
        ],
        "account_name_header": [
            ".slds-page-header__title",
            "h1",
            "[data-testid='account-name-header']"
        ]
    }
    
    # Contact Page Locators
    CONTACT = {
        "new_button": [
            "a[title='New']",
            "[data-testid='new-contact']",
            "button[title='New']"
        ],
        "first_name": [
            "input[name='firstName']",
            "#firstName",
            "[data-testid='first-name']"
        ],
        "last_name": [
            "input[name='lastName']",
            "#lastName",
            "[data-testid='last-name']"
        ],
        "email": [
            "input[name='Email']",
            "#Email",
            "[data-testid='email']"
        ],
        "phone": [
            "input[name='Phone']",
            "#Phone",
            "[data-testid='phone']"
        ],
        "account_name": [
            "input[name='AccountId']",
            "#AccountId",
            "[data-testid='account-name']"
        ],
        "title": [
            "input[name='Title']",
            "#Title",
            "[data-testid='title']"
        ],
        "department": [
            "input[name='Department']",
            "#Department",
            "[data-testid='department']"
        ],
        "save_button": [
            "button[name='save']",
            "[data-testid='save-button']",
            "input[name='save']"
        ],
        "contact_name_header": [
            ".slds-page-header__title",
            "h1",
            "[data-testid='contact-name-header']"
        ]
    }
    
    # Experience Site Locators
    EXPERIENCE_SITE = {
        "login_link": [
            "a[href*='login']",
            "[data-testid='login-link']",
            ".login-link"
        ],
        "username": [
            "input[name='username']",
            "#username",
            "input[type='email']"
        ],
        "password": [
            "input[name='password']",
            "#password",
            "input[type='password']"
        ],
        "login_button": [
            "button[type='submit']",
            "input[type='submit']",
            "[data-testid='login-button']"
        ],
        "profile_dropdown": [
            ".profile-dropdown",
            "[data-testid='profile-dropdown']",
            ".user-menu"
        ],
        "logout_link": [
            "a[href*='logout']",
            "[data-testid='logout-link']",
            ".logout-link"
        ]
    }
    
    # Common UI Elements
    COMMON = {
        "loading_spinner": [
            ".slds-spinner",
            "[data-testid='loading']",
            ".loading"
        ],
        "toast_message": [
            ".slds-notify",
            "[data-testid='toast']",
            ".toast"
        ],
        "success_message": [
            ".slds-notify--success",
            "[data-testid='success-message']",
            ".success-message"
        ],
        "error_message": [
            ".slds-notify--error",
            "[data-testid='error-message']",
            ".error-message"
        ],
        "modal": [
            ".slds-modal",
            "[data-testid='modal']",
            ".modal"
        ],
        "modal_close": [
            ".slds-modal__close",
            "[data-testid='modal-close']",
            ".modal-close"
        ]
    }
    
    # Navigation Locators
    NAVIGATION = {
        "setup_gear": [
            ".slds-icon-utility-setup",
            "[data-testid='setup-gear']",
            ".setup-gear"
        ],
        "user_menu": [
            ".slds-global-header__item--user",
            "[data-testid='user-menu']",
            ".user-menu"
        ],
        "logout": [
            "a[href*='logout']",
            "[data-testid='logout']",
            ".logout"
        ]
    }

class LocatorStrategy:
    """Dynamic locator strategy with fallback mechanisms."""
    
    @staticmethod
    def get_locator(locator_dict: Dict[str, List[str]], key: str) -> str:
        """
        Get the first available locator from a list of fallback locators.
        
        Args:
            locator_dict: Dictionary containing locator lists
            key: Key to retrieve locators for
            
        Returns:
            First locator from the list
        """
        if key not in locator_dict:
            raise KeyError(f"Locator key '{key}' not found in locator dictionary")
        
        locators = locator_dict[key]
        if not locators:
            raise ValueError(f"No locators defined for key '{key}'")
        
        return locators[0]  # Return the first (most reliable) locator
    
    @staticmethod
    def get_all_locators(locator_dict: Dict[str, List[str]], key: str) -> List[str]:
        """
        Get all fallback locators for a given key.
        
        Args:
            locator_dict: Dictionary containing locator lists
            key: Key to retrieve locators for
            
        Returns:
            List of all locators for the key
        """
        if key not in locator_dict:
            raise KeyError(f"Locator key '{key}' not found in locator dictionary")
        
        return locator_dict[key]
    
    @staticmethod
    def get_dynamic_locator(base_locator: str, dynamic_value: str) -> str:
        """
        Create a dynamic locator by replacing placeholders.
        
        Args:
            base_locator: Base locator with placeholder
            dynamic_value: Value to replace placeholder with
            
        Returns:
            Dynamic locator with replaced value
        """
        return base_locator.replace("{value}", dynamic_value)
    
    @staticmethod
    def get_text_based_locator(text: str, element_type: str = "button") -> str:
        """
        Create a locator based on text content.
        
        Args:
            text: Text content to search for
            element_type: Type of element (button, link, etc.)
            
        Returns:
            Text-based locator
        """
        return f"{element_type}:has-text('{text}')"
    
    @staticmethod
    def get_attribute_based_locator(attribute: str, value: str, element_type: str = "*") -> str:
        """
        Create a locator based on attribute value.
        
        Args:
            attribute: Attribute name
            value: Attribute value
            element_type: Type of element
            
        Returns:
            Attribute-based locator
        """
        return f"{element_type}[{attribute}='{value}']"
