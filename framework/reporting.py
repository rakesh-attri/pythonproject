"""
Reporting and logging utilities for the test automation framework.
"""
import os
import json
import logging
import allure
from datetime import datetime
from typing import Dict, Any, Optional
from pathlib import Path

class ReportingManager:
    """Manages test reporting and logging."""
    
    def __init__(self):
        self.reports_dir = "reports"
        self.logs_dir = "logs"
        self.ensure_directories()
        self.setup_logging()
    
    def ensure_directories(self) -> None:
        """Ensure required directories exist."""
        os.makedirs(self.reports_dir, exist_ok=True)
        os.makedirs(self.logs_dir, exist_ok=True)
    
    def setup_logging(self) -> None:
        """Setup logging configuration."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = os.path.join(self.logs_dir, f"test_execution_{timestamp}.log")
        
        # Configure root logger
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger(__name__)
        self.logger.info("Logging setup completed")
    
    def attach_text_to_report(self, content: str, name: str) -> None:
        """Attach text content to Allure report."""
        allure.attach(content, name=name, attachment_type=allure.attachment_type.TEXT)
    
    def attach_json_to_report(self, data: Dict[Any, Any], name: str) -> None:
        """Attach JSON data to Allure report."""
        json_content = json.dumps(data, indent=2)
        allure.attach(json_content, name=name, attachment_type=allure.attachment_type.JSON)
    
    def attach_html_to_report(self, html_content: str, name: str) -> None:
        """Attach HTML content to Allure report."""
        allure.attach(html_content, name=name, attachment_type=allure.attachment_type.HTML)
    
    def log_test_start(self, test_name: str, test_data: Dict[Any, Any] = None) -> None:
        """Log test start information."""
        self.logger.info(f"Starting test: {test_name}")
        allure.step(f"Test started: {test_name}")
        
        if test_data:
            self.attach_json_to_report(test_data, "Test Data")
    
    def log_test_end(self, test_name: str, status: str, duration: float = None) -> None:
        """Log test end information."""
        self.logger.info(f"Test {status}: {test_name}")
        if duration:
            self.logger.info(f"Test duration: {duration:.2f} seconds")
        
        allure.step(f"Test {status}: {test_name}")
    
    def log_step(self, step_name: str, step_data: Dict[Any, Any] = None) -> None:
        """Log a test step."""
        self.logger.info(f"Step: {step_name}")
        allure.step(step_name)
        
        if step_data:
            self.attach_json_to_report(step_data, f"Step Data: {step_name}")
    
    def log_error(self, error_message: str, error_details: Dict[Any, Any] = None) -> None:
        """Log an error."""
        self.logger.error(error_message)
        allure.step(f"Error: {error_message}")
        
        if error_details:
            self.attach_json_to_report(error_details, "Error Details")
    
    def log_warning(self, warning_message: str) -> None:
        """Log a warning."""
        self.logger.warning(warning_message)
        allure.step(f"Warning: {warning_message}")
    
    def log_info(self, info_message: str) -> None:
        """Log an info message."""
        self.logger.info(info_message)
        allure.step(f"Info: {info_message}")
    
    def create_test_summary(self, test_results: Dict[str, Any]) -> str:
        """Create a test execution summary."""
        summary = f"""
Test Execution Summary
=====================
Execution Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Total Tests: {test_results.get('total', 0)}
Passed: {test_results.get('passed', 0)}
Failed: {test_results.get('failed', 0)}
Skipped: {test_results.get('skipped', 0)}
Success Rate: {(test_results.get('passed', 0) / max(test_results.get('total', 1), 1)) * 100:.1f}%
        """
        return summary.strip()
    
    def save_test_results(self, results: Dict[str, Any]) -> str:
        """Save test results to JSON file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        results_file = os.path.join(self.reports_dir, f"test_results_{timestamp}.json")
        
        with open(results_file, 'w') as f:
            json.dump(results, f, indent=2)
        
        self.logger.info(f"Test results saved to: {results_file}")
        return results_file
    
    def generate_allure_environment(self, environment_data: Dict[str, str]) -> None:
        """Generate Allure environment file."""
        env_file = os.path.join(self.reports_dir, "allure-results", "environment.properties")
        os.makedirs(os.path.dirname(env_file), exist_ok=True)
        
        with open(env_file, 'w') as f:
            for key, value in environment_data.items():
                f.write(f"{key}={value}\n")
        
        self.logger.info(f"Allure environment file created: {env_file}")
    
    def attach_browser_info(self, page) -> None:
        """Attach browser information to the report."""
        try:
            browser_info = {
                "user_agent": page.evaluate("navigator.userAgent"),
                "viewport": page.viewport_size,
                "url": page.url,
                "title": page.title()
            }
            self.attach_json_to_report(browser_info, "Browser Information")
        except Exception as e:
            self.logger.warning(f"Could not attach browser info: {str(e)}")
    
    def attach_network_info(self, page) -> None:
        """Attach network information to the report."""
        try:
            network_info = {
                "connection_type": page.evaluate("navigator.connection?.effectiveType"),
                "downlink": page.evaluate("navigator.connection?.downlink"),
                "rtt": page.evaluate("navigator.connection?.rtt")
            }
            self.attach_json_to_report(network_info, "Network Information")
        except Exception as e:
            self.logger.warning(f"Could not attach network info: {str(e)}")
    
    def create_custom_allure_links(self, links: Dict[str, str]) -> None:
        """Create custom Allure links."""
        for name, url in links.items():
            allure.link(url, name=name)
    
    def add_allure_tag(self, tag: str) -> None:
        """Add a tag to the current test."""
        allure.tag(tag)
    
    def add_allure_label(self, name: str, value: str) -> None:
        """Add a label to the current test."""
        allure.label(name, value)
    
    def add_allure_parameter(self, name: str, value: str) -> None:
        """Add a parameter to the current test."""
        allure.parameter(name, value)
    
    def create_test_data_attachment(self, test_data: Dict[Any, Any], test_name: str) -> None:
        """Create a test data attachment."""
        self.attach_json_to_report(test_data, f"Test Data for {test_name}")
    
    def log_performance_metrics(self, metrics: Dict[str, float]) -> None:
        """Log performance metrics."""
        self.logger.info("Performance Metrics:")
        for metric, value in metrics.items():
            self.logger.info(f"  {metric}: {value:.2f}ms")
        
        self.attach_json_to_report(metrics, "Performance Metrics")

# Global instance for easy access
reporting_manager = ReportingManager()
