"""
Base page class providing common functionality for all page objects.
"""
import os
import logging
import allure
from datetime import datetime
from playwright.sync_api import Page, expect
from typing import Optional, List, Dict, Any

logger = logging.getLogger(__name__)

class BasePage:
    """Base page class with common functionality for all page objects."""
    
    def __init__(self, page: Page):
        self.page = page
        self.logger = logging.getLogger(self.__class__.__name__)
    
    def navigate_to(self, url: str) -> None:
        """Navigate to a specific URL."""
        try:
            self.logger.info(f"Navigating to: {url}")
            self.page.goto(url)
            self.wait_for_page_load()
            allure.attach(f"Navigated to: {url}", name="Navigation", attachment_type=allure.attachment_type.TEXT)
        except Exception as e:
            self.logger.error(f"Failed to navigate to {url}: {str(e)}")
            self.capture_screenshot("navigation_error")
            raise
    
    def wait_for_page_load(self, timeout: int = 30000) -> None:
        """Wait for page to load completely."""
        try:
            self.page.wait_for_load_state("networkidle", timeout=timeout)
            self.logger.debug("Page loaded successfully")
        except Exception as e:
            self.logger.warning(f"Page load timeout: {str(e)}")
    
    def wait_for_element(self, locator: str, timeout: int = 30000, state: str = "visible") -> None:
        """Wait for an element to be in the specified state."""
        try:
            self.page.wait_for_selector(locator, timeout=timeout, state=state)
            self.logger.debug(f"Element found: {locator}")
        except Exception as e:
            self.logger.error(f"Element not found: {locator} - {str(e)}")
            self.capture_screenshot("element_not_found")
            raise
    
    def click_element(self, locator: str, timeout: int = 30000) -> None:
        """Click an element with proper wait and error handling."""
        try:
            self.wait_for_element(locator, timeout)
            self.page.click(locator)
            self.logger.info(f"Clicked element: {locator}")
            allure.attach(f"Clicked element: {locator}", name="Element Click", attachment_type=allure.attachment_type.TEXT)
        except Exception as e:
            self.logger.error(f"Failed to click element {locator}: {str(e)}")
            self.capture_screenshot("click_error")
            raise
    
    def fill_text(self, locator: str, text: str, timeout: int = 30000) -> None:
        """Fill text in an input field with proper wait and error handling."""
        try:
            self.wait_for_element(locator, timeout)
            self.page.fill(locator, text)
            self.logger.info(f"Filled text in element: {locator}")
            allure.attach(f"Filled text '{text}' in element: {locator}", name="Text Input", attachment_type=allure.attachment_type.TEXT)
        except Exception as e:
            self.logger.error(f"Failed to fill text in element {locator}: {str(e)}")
            self.capture_screenshot("fill_text_error")
            raise
    
    def get_text(self, locator: str, timeout: int = 30000) -> str:
        """Get text from an element."""
        try:
            self.wait_for_element(locator, timeout)
            text = self.page.text_content(locator)
            self.logger.debug(f"Retrieved text from element: {locator}")
            return text or ""
        except Exception as e:
            self.logger.error(f"Failed to get text from element {locator}: {str(e)}")
            self.capture_screenshot("get_text_error")
            raise
    
    def select_dropdown_option(self, locator: str, value: str, timeout: int = 30000) -> None:
        """Select an option from a dropdown."""
        try:
            self.wait_for_element(locator, timeout)
            self.page.select_option(locator, value)
            self.logger.info(f"Selected option '{value}' from dropdown: {locator}")
            allure.attach(f"Selected option '{value}' from dropdown: {locator}", name="Dropdown Selection", attachment_type=allure.attachment_type.TEXT)
        except Exception as e:
            self.logger.error(f"Failed to select option from dropdown {locator}: {str(e)}")
            self.capture_screenshot("dropdown_error")
            raise
    
    def is_element_visible(self, locator: str, timeout: int = 5000) -> bool:
        """Check if an element is visible."""
        try:
            self.page.wait_for_selector(locator, timeout=timeout, state="visible")
            return True
        except:
            return False
    
    def is_element_present(self, locator: str, timeout: int = 5000) -> bool:
        """Check if an element is present in the DOM."""
        try:
            self.page.wait_for_selector(locator, timeout=timeout, state="attached")
            return True
        except:
            return False
    
    def wait_for_text(self, locator: str, text: str, timeout: int = 30000) -> None:
        """Wait for specific text to appear in an element."""
        try:
            expect(self.page.locator(locator)).to_contain_text(text, timeout=timeout)
            self.logger.debug(f"Text '{text}' found in element: {locator}")
        except Exception as e:
            self.logger.error(f"Text '{text}' not found in element {locator}: {str(e)}")
            self.capture_screenshot("text_not_found")
            raise
    
    def scroll_to_element(self, locator: str) -> None:
        """Scroll to make an element visible."""
        try:
            self.page.locator(locator).scroll_into_view_if_needed()
            self.logger.debug(f"Scrolled to element: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to scroll to element {locator}: {str(e)}")
    
    def capture_screenshot(self, name: str = None) -> str:
        """Capture a screenshot and attach it to the test report."""
        try:
            if not name:
                name = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            screenshot_path = f"screenshots/{name}.png"
            os.makedirs("screenshots", exist_ok=True)
            
            self.page.screenshot(path=screenshot_path, full_page=True)
            
            # Attach to Allure report
            with open(screenshot_path, "rb") as f:
                allure.attach(f.read(), name=name, attachment_type=allure.attachment_type.PNG)
            
            self.logger.info(f"Screenshot captured: {screenshot_path}")
            return screenshot_path
        except Exception as e:
            self.logger.error(f"Failed to capture screenshot: {str(e)}")
            return ""
    
    def get_page_title(self) -> str:
        """Get the current page title."""
        try:
            title = self.page.title()
            self.logger.debug(f"Page title: {title}")
            return title
        except Exception as e:
            self.logger.error(f"Failed to get page title: {str(e)}")
            return ""
    
    def get_current_url(self) -> str:
        """Get the current page URL."""
        try:
            url = self.page.url
            self.logger.debug(f"Current URL: {url}")
            return url
        except Exception as e:
            self.logger.error(f"Failed to get current URL: {str(e)}")
            return ""
    
    def refresh_page(self) -> None:
        """Refresh the current page."""
        try:
            self.page.reload()
            self.wait_for_page_load()
            self.logger.info("Page refreshed successfully")
        except Exception as e:
            self.logger.error(f"Failed to refresh page: {str(e)}")
            raise
    
    def handle_alert(self, accept: bool = True) -> None:
        """Handle JavaScript alerts."""
        try:
            if accept:
                self.page.on("dialog", lambda dialog: dialog.accept())
            else:
                self.page.on("dialog", lambda dialog: dialog.dismiss())
            self.logger.info(f"Alert handled: {'accepted' if accept else 'dismissed'}")
        except Exception as e:
            self.logger.error(f"Failed to handle alert: {str(e)}")
    
    def wait_for_network_idle(self, timeout: int = 30000) -> None:
        """Wait for network to be idle."""
        try:
            self.page.wait_for_load_state("networkidle", timeout=timeout)
            self.logger.debug("Network is idle")
        except Exception as e:
            self.logger.warning(f"Network idle timeout: {str(e)}")
    
    def get_element_attribute(self, locator: str, attribute: str, timeout: int = 30000) -> str:
        """Get an attribute value from an element."""
        try:
            self.wait_for_element(locator, timeout)
            value = self.page.get_attribute(locator, attribute)
            self.logger.debug(f"Retrieved attribute '{attribute}' from element: {locator}")
            return value or ""
        except Exception as e:
            self.logger.error(f"Failed to get attribute from element {locator}: {str(e)}")
            raise
