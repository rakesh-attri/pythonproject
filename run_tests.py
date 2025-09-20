#!/usr/bin/env python3
"""
Test execution script for Salesforce test automation framework.
"""
import os
import sys
import argparse
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("✅ Success!")
        if result.stdout:
            print("Output:", result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("❌ Failed!")
        print("Error:", e.stderr)
        return False

def setup_environment():
    """Setup the test environment."""
    print("Setting up test environment...")
    
    # Create necessary directories
    directories = ["reports", "logs", "screenshots", "videos", "test_data"]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created directory: {directory}")
    
    # Generate test data
    print("Generating test data...")
    try:
        from framework.test_data import test_data_manager
        test_data_manager.generate_all_test_data()
        print("✅ Test data generated successfully")
    except Exception as e:
        print(f"❌ Failed to generate test data: {str(e)}")
        return False
    
    return True

def install_dependencies():
    """Install required dependencies."""
    print("Installing dependencies...")
    
    commands = [
        ("pip install -r requirements.txt", "Installing Python packages"),
        ("playwright install", "Installing Playwright browsers")
    ]
    
    for command, description in commands:
        if not run_command(command, description):
            return False
    
    return True

def run_tests(test_type="all", parallel=False, browser="chromium", headless=False):
    """Run tests based on the specified parameters."""
    print(f"Running {test_type} tests...")
    
    # Base pytest command
    base_command = "pytest"
    
    # Add markers based on test type
    if test_type == "smoke":
        base_command += " -m smoke"
    elif test_type == "regression":
        base_command += " -m regression"
    elif test_type == "login":
        base_command += " -m login"
    elif test_type == "account":
        base_command += " -m account"
    elif test_type == "contact":
        base_command += " -m contact"
    elif test_type == "experience_site":
        base_command += " -m experience_site"
    
    # Add parallel execution
    if parallel:
        base_command += " -n auto"
    
    # Add browser and headless options
    base_command += f" --browser {browser}"
    if not headless:
        base_command += " --headed"
    
    # Add reporting options
    base_command += " --alluredir=reports/allure-results"
    base_command += " --html=reports/report.html"
    base_command += " --self-contained-html"
    base_command += " -v"
    
    return run_command(base_command, f"Running {test_type} tests")

def generate_allure_report():
    """Generate Allure report."""
    print("Generating Allure report...")
    
    command = "allure generate reports/allure-results -o reports/allure-report --clean"
    return run_command(command, "Generating Allure report")

def open_reports():
    """Open test reports."""
    print("Opening test reports...")
    
    # Open HTML report
    html_report = Path("reports/report.html")
    if html_report.exists():
        if sys.platform == "win32":
            os.startfile(html_report)
        elif sys.platform == "darwin":
            subprocess.run(["open", html_report])
        else:
            subprocess.run(["xdg-open", html_report])
    
    # Serve Allure report
    allure_report = Path("reports/allure-report")
    if allure_report.exists():
        print("Starting Allure server...")
        subprocess.Popen(["allure", "serve", "reports/allure-results"])

def main():
    """Main function."""
    parser = argparse.ArgumentParser(description="Salesforce Test Automation Framework")
    parser.add_argument("--test-type", choices=["all", "smoke", "regression", "login", "account", "contact", "experience_site"], 
                       default="all", help="Type of tests to run")
    parser.add_argument("--parallel", action="store_true", help="Run tests in parallel")
    parser.add_argument("--browser", choices=["chromium", "firefox", "webkit"], 
                       default="chromium", help="Browser to use for tests")
    parser.add_argument("--headless", action="store_true", help="Run browser in headless mode")
    parser.add_argument("--setup-only", action="store_true", help="Only setup environment")
    parser.add_argument("--install-deps", action="store_true", help="Install dependencies")
    parser.add_argument("--generate-report", action="store_true", help="Generate Allure report only")
    parser.add_argument("--open-reports", action="store_true", help="Open test reports")
    
    args = parser.parse_args()
    
    print("🚀 Salesforce Test Automation Framework")
    print("=" * 50)
    
    # Install dependencies if requested
    if args.install_deps:
        if not install_dependencies():
            sys.exit(1)
        return
    
    # Setup environment
    if not setup_environment():
        sys.exit(1)
    
    if args.setup_only:
        print("✅ Environment setup completed")
        return
    
    # Generate report only
    if args.generate_report:
        if not generate_allure_report():
            sys.exit(1)
        return
    
    # Open reports
    if args.open_reports:
        open_reports()
        return
    
    # Run tests
    if not run_tests(args.test_type, args.parallel, args.browser, args.headless):
        sys.exit(1)
    
    # Generate Allure report
    if not generate_allure_report():
        print("⚠️  Failed to generate Allure report, but tests completed")
    
    print("\n🎉 Test execution completed successfully!")
    print("📊 Reports available in:")
    print("   - HTML Report: reports/report.html")
    print("   - Allure Report: reports/allure-report/")
    print("   - Screenshots: screenshots/")
    print("   - Logs: logs/")

if __name__ == "__main__":
    main()
