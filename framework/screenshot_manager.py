"""
Screenshot management for test automation framework.
"""
import os
import allure
import logging
from datetime import datetime
from typing import Optional
from playwright.sync_api import Page

logger = logging.getLogger(__name__)

class ScreenshotManager:
    """Manages screenshot capture and attachment to test reports."""
    
    def __init__(self, page: Page):
        self.page = page
        self.screenshot_dir = "screenshots"
        self.ensure_screenshot_directory()
    
    def ensure_screenshot_directory(self) -> None:
        """Ensure the screenshot directory exists."""
        os.makedirs(self.screenshot_dir, exist_ok=True)
    
    def capture_screenshot(self, name: str = None, full_page: bool = True) -> str:
        """
        Capture a screenshot and attach it to the test report.
        
        Args:
            name: Name for the screenshot file
            full_page: Whether to capture the full page or just the viewport
            
        Returns:
            Path to the captured screenshot
        """
        try:
            if not name:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]  # Include milliseconds
                name = f"screenshot_{timestamp}"
            
            # Ensure name is safe for filename
            safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).rstrip()
            safe_name = safe_name.replace(' ', '_')
            
            screenshot_path = os.path.join(self.screenshot_dir, f"{safe_name}.png")
            
            # Capture screenshot
            self.page.screenshot(path=screenshot_path, full_page=full_page)
            
            # Attach to Allure report
            with open(screenshot_path, "rb") as f:
                allure.attach(
                    f.read(), 
                    name=name, 
                    attachment_type=allure.attachment_type.PNG
                )
            
            logger.info(f"Screenshot captured: {screenshot_path}")
            return screenshot_path
            
        except Exception as e:
            logger.error(f"Failed to capture screenshot: {str(e)}")
            return ""
    
    def capture_screenshot_on_failure(self, test_name: str) -> str:
        """Capture screenshot specifically for test failures."""
        name = f"FAILURE_{test_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        return self.capture_screenshot(name)
    
    def capture_screenshot_on_success(self, test_name: str) -> str:
        """Capture screenshot specifically for test success."""
        name = f"SUCCESS_{test_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        return self.capture_screenshot(name)
    
    def capture_screenshot_on_error(self, test_name: str, error_message: str) -> str:
        """Capture screenshot specifically for test errors."""
        safe_error = "".join(c for c in error_message[:50] if c.isalnum() or c in (' ', '-', '_')).rstrip()
        name = f"ERROR_{test_name}_{safe_error}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        return self.capture_screenshot(name)
    
    def capture_element_screenshot(self, selector: str, name: str = None) -> str:
        """
        Capture screenshot of a specific element.
        
        Args:
            selector: CSS selector for the element
            name: Name for the screenshot file
            
        Returns:
            Path to the captured screenshot
        """
        try:
            if not name:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                name = f"element_{timestamp}"
            
            safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).rstrip()
            safe_name = safe_name.replace(' ', '_')
            
            screenshot_path = os.path.join(self.screenshot_dir, f"{safe_name}.png")
            
            # Capture element screenshot
            element = self.page.locator(selector)
            element.screenshot(path=screenshot_path)
            
            # Attach to Allure report
            with open(screenshot_path, "rb") as f:
                allure.attach(
                    f.read(), 
                    name=f"Element Screenshot: {name}", 
                    attachment_type=allure.attachment_type.PNG
                )
            
            logger.info(f"Element screenshot captured: {screenshot_path}")
            return screenshot_path
            
        except Exception as e:
            logger.error(f"Failed to capture element screenshot: {str(e)}")
            return ""
    
    def capture_comparison_screenshots(self, before_name: str, after_name: str) -> tuple:
        """
        Capture before and after screenshots for comparison.
        
        Args:
            before_name: Name for the before screenshot
            after_name: Name for the after screenshot
            
        Returns:
            Tuple of (before_path, after_path)
        """
        before_path = self.capture_screenshot(f"BEFORE_{before_name}")
        after_path = self.capture_screenshot(f"AFTER_{after_name}")
        return before_path, after_path
    
    def cleanup_old_screenshots(self, days_to_keep: int = 7) -> None:
        """
        Clean up old screenshot files.
        
        Args:
            days_to_keep: Number of days to keep screenshots
        """
        try:
            import time
            current_time = time.time()
            cutoff_time = current_time - (days_to_keep * 24 * 60 * 60)
            
            for filename in os.listdir(self.screenshot_dir):
                file_path = os.path.join(self.screenshot_dir, filename)
                if os.path.isfile(file_path) and os.path.getmtime(file_path) < cutoff_time:
                    os.remove(file_path)
                    logger.info(f"Deleted old screenshot: {filename}")
                    
        except Exception as e:
            logger.error(f"Failed to cleanup old screenshots: {str(e)}")
    
    def get_screenshot_count(self) -> int:
        """Get the number of screenshots in the directory."""
        try:
            return len([f for f in os.listdir(self.screenshot_dir) if f.endswith('.png')])
        except:
            return 0
