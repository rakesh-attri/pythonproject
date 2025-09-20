"""
Global pytest configuration and fixtures for the Salesforce test automation framework.
"""
import os
import logging
import pytest
from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure logging
def setup_logging():
    """Setup logging configuration for the test framework."""
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(log_dir, f"test_execution_{timestamp}.log")
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    
    return logging.getLogger(__name__)

logger = setup_logging()

@pytest.fixture(scope="session")
def browser_context_args():
    """Browser context arguments for Playwright."""
    return {
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
        "record_video_dir": "videos/",
        "record_video_size": {"width": 1920, "height": 1080}
    }

@pytest.fixture(scope="function")
def browser_context(browser, browser_context_args):
    """Create a new browser context for each test."""
    context = browser.new_context(**browser_context_args)
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(browser_context):
    """Create a new page for each test."""
    page = browser_context.new_page()
    
    # Set default timeout
    page.set_default_timeout(30000)
    page.set_default_navigation_timeout(60000)
    
    yield page
    page.close()

@pytest.fixture(scope="session")
def test_data():
    """Load test data from environment variables or default values."""
    return {
        "salesforce_url": os.getenv("SALESFORCE_URL", "https://login.salesforce.com"),
        "username": os.getenv("SALESFORCE_USERNAME"),
        "password": os.getenv("SALESFORCE_PASSWORD"),
        "experience_site_url": os.getenv("EXPERIENCE_SITE_URL"),
        "test_account_name": os.getenv("TEST_ACCOUNT_NAME", "Test Account"),
        "test_contact_email": os.getenv("TEST_CONTACT_EMAIL", "test@example.com")
    }

@pytest.fixture(autouse=True)
def test_logger(request):
    """Automatic fixture to log test execution."""
    test_name = request.node.name
    logger.info(f"Starting test: {test_name}")
    
    def log_test_result():
        if request.node.rep_call.failed:
            logger.error(f"Test failed: {test_name}")
        elif request.node.rep_call.skipped:
            logger.warning(f"Test skipped: {test_name}")
        else:
            logger.info(f"Test passed: {test_name}")
    
    request.addfinalizer(log_test_result)
    return logger

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture test results for reporting."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    """Setup test environment before running tests."""
    # Create necessary directories
    directories = ["logs", "reports", "screenshots", "videos", "test_data"]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    logger.info("Test environment setup completed")
    yield
    logger.info("Test execution completed")
