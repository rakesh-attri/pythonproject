@echo off
REM Salesforce Test Automation Framework Setup Script for Windows

echo 🚀 Setting up Salesforce Test Automation Framework
echo ==================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.9+ and try again.
    pause
    exit /b 1
)

echo ✅ Python detected

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed. Please install Node.js 16+ and try again.
    pause
    exit /b 1
)

echo ✅ Node.js detected

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip

REM Install Python dependencies
echo 📚 Installing Python dependencies...
pip install -r requirements.txt

REM Install Playwright browsers
echo 🌐 Installing Playwright browsers...
playwright install

REM Create necessary directories
echo 📁 Creating directories...
if not exist reports mkdir reports
if not exist logs mkdir logs
if not exist screenshots mkdir screenshots
if not exist videos mkdir videos
if not exist test_data mkdir test_data

REM Copy environment file if it doesn't exist
if not exist .env (
    echo 📝 Creating environment file...
    copy env.example .env
    echo ⚠️  Please edit .env file with your Salesforce credentials
)

REM Generate test data
echo 🎲 Generating test data...
python -c "from framework.test_data import test_data_manager; test_data_manager.generate_all_test_data()"

echo.
echo 🎉 Setup completed successfully!
echo.
echo Next steps:
echo 1. Edit .env file with your Salesforce credentials
echo 2. Activate virtual environment: venv\Scripts\activate.bat
echo 3. Run tests: python run_tests.py --test-type smoke
echo.
echo For more information, see README.md
pause
