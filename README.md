# Salesforce Test Automation Framework

A comprehensive pytest-based test automation framework for Salesforce applications using Playwright and the Page Object Model (POM) design pattern.

## 🚀 Features

- **Robust Framework Structure**: Base class with common setup, teardown, and utility functions
- **Page Object Model**: Clean separation of test logic and page interactions
- **Dynamic Locators**: Reliable handling of Salesforce UI elements with fallback strategies
- **Data-Driven Testing**: Parameterized tests with comprehensive test data management
- **Rich Reporting**: Allure reporting with detailed execution logs and screenshots
- **Screenshot Capture**: Automatic screenshots on test success, failure, and error events
- **CI/CD Ready**: Jenkins pipeline and GitHub Actions configurations
- **Docker Support**: Containerized test execution with Docker Compose

## 📋 Test Coverage

- **Login Functionality**: Valid/invalid credentials, form validation, error handling
- **Account Management**: Account creation with various data combinations
- **Contact Management**: Contact creation with comprehensive field validation
- **Experience Site**: Contact credential login to Salesforce Experience Cloud

## 🛠️ Prerequisites

- Python 3.9+
- Node.js 16+ (for Playwright)
- Git

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd salesforce-test-automation
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

4. **Setup environment variables**
   ```bash
   cp env.example .env
   # Edit .env with your Salesforce credentials
   ```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# Salesforce Login Credentials
SALESFORCE_USERNAME=your_username@example.com
SALESFORCE_PASSWORD=your_password
SALESFORCE_URL=https://login.salesforce.com

# Experience Site Credentials
EXPERIENCE_SITE_URL=https://your-community.force.com
EXPERIENCE_SITE_USERNAME=contact@example.com
EXPERIENCE_SITE_PASSWORD=contact_password
```

### Test Data

The framework automatically generates test data using Faker. You can also provide custom test data by modifying the `framework/test_data.py` file.

## 🧪 Running Tests

### Quick Start

```bash
# Run all tests
python run_tests.py

# Run smoke tests only
python run_tests.py --test-type smoke

# Run tests in parallel
python run_tests.py --parallel

# Run specific test suite
python run_tests.py --test-type login
```

### Using pytest directly

```bash
# Run all tests
pytest

# Run smoke tests
pytest -m smoke

# Run regression tests
pytest -m regression

# Run specific test file
pytest tests/test_login.py

# Run with specific browser
pytest --browser firefox

# Run in headless mode
pytest --headed=false
```

### Test Markers

- `@pytest.mark.smoke`: Critical functionality tests
- `@pytest.mark.regression`: Comprehensive test suite
- `@pytest.mark.login`: Login-related tests
- `@pytest.mark.account`: Account management tests
- `@pytest.mark.contact`: Contact management tests
- `@pytest.mark.experience_site`: Experience Site tests

## 📊 Reporting

### HTML Reports
HTML reports are generated automatically in the `reports/` directory.

### Allure Reports
```bash
# Generate Allure report
allure generate reports/allure-results -o reports/allure-report --clean

# Serve Allure report
allure serve reports/allure-results
```

### Screenshots
Screenshots are automatically captured and stored in the `screenshots/` directory.

## 🐳 Docker Support

### Using Docker Compose

```bash
# Run tests in Docker
docker-compose up test-runner

# Run with Allure server
docker-compose up
```

### Using Docker directly

```bash
# Build image
docker build -t salesforce-tests .

# Run tests
docker run -v $(pwd)/reports:/app/reports salesforce-tests
```

## 🔄 CI/CD Integration

### Jenkins Pipeline

The framework includes a `Jenkinsfile` for Jenkins pipeline integration:

```groovy
pipeline {
    agent any
    stages {
        stage('Setup') { ... }
        stage('Run Tests') { ... }
        stage('Generate Reports') { ... }
    }
}
```

### GitHub Actions

GitHub Actions workflow is configured in `.github/workflows/ci.yml` for automated testing on push/PR.

## 📁 Project Structure

```
salesforce-test-automation/
├── framework/                 # Core framework components
│   ├── base_page.py          # Base page class
│   ├── locators.py           # Dynamic locator strategies
│   ├── pages/                # Page Object Model classes
│   │   ├── login_page.py
│   │   ├── account_page.py
│   │   ├── contact_page.py
│   │   └── experience_site_page.py
│   ├── test_data.py          # Test data management
│   ├── screenshot_manager.py # Screenshot utilities
│   └── reporting.py          # Reporting utilities
├── tests/                    # Test implementations
│   ├── test_login.py
│   ├── test_account_creation.py
│   ├── test_contact_creation.py
│   └── test_experience_site_login.py
├── reports/                  # Test reports
├── screenshots/              # Screenshots
├── logs/                     # Execution logs
├── test_data/                # Generated test data
├── conftest.py              # Pytest configuration
├── pytest.ini              # Pytest settings
├── requirements.txt         # Python dependencies
├── Jenkinsfile              # Jenkins pipeline
├── docker-compose.yml       # Docker configuration
└── README.md               # This file
```

## 🔧 Framework Components

### Base Page Class
- Common setup and teardown functionality
- Utility methods for element interaction
- Screenshot capture capabilities
- Error handling and logging

### Dynamic Locators
- Fallback locator strategies
- Salesforce-specific element handling
- Wait strategies for dynamic content

### Page Objects
- Login page functionality
- Account management operations
- Contact management operations
- Experience Site interactions

### Test Data Management
- Automated test data generation
- Support for JSON and Excel formats
- Faker integration for realistic data

### Reporting & Logging
- Comprehensive logging with timestamps
- Allure integration for rich reports
- Screenshot attachment to reports
- Performance metrics tracking

## 🚨 Troubleshooting

### Common Issues

1. **Playwright browser installation**
   ```bash
   playwright install --with-deps
   ```

2. **Environment variables not loaded**
   - Ensure `.env` file exists and contains required variables
   - Check file permissions

3. **Test failures due to timing**
   - Increase timeout values in `framework/base_page.py`
   - Add explicit waits for dynamic elements

4. **Screenshot capture issues**
   - Ensure `screenshots/` directory exists
   - Check disk space availability

### Debug Mode

Run tests with debug logging:
```bash
pytest --log-cli-level=DEBUG -v
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the test logs in the `logs/` directory

## 🔄 Version History

- **v1.0.0**: Initial release with core functionality
  - Login, Account, Contact, and Experience Site test coverage
  - Page Object Model implementation
  - Allure reporting integration
  - CI/CD pipeline configuration
