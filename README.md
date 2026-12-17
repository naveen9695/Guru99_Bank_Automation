# Guru99 Bank Automation Testing

## Project Overview

This project is an automation testing framework developed
using Python, Selenium WebDriver and Pytest to validate
the functionality of the Guru99 Bank application.

The framework follows the Page Object Model design pattern.

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Openpyxl
- Python-dotenv
- Pytest-html
- Visual Studio Code
- Git and GitHub

## Framework Features

- Page Object Model
- Cross-browser testing
- Excel-based test data
- Environment-based configuration
- Reusable Pytest fixtures
- Explicit waits
- HTML report generation

## Test Cases

| Test Case | Description |
|-----------|-------------|
| TC-01 | Validate login page title |
| TC-02 | Validate login page UI elements |
| TC-03 | Validate successful login |
| TC-04 | Validate manager home page title |
| TC-05 | Validate manager home page hyperlinks |

## Project Structure

- pages: Page classes and element locators
- tests: Automation test cases
- utilities: Configuration and Excel readers
- testdata: Excel test data generated locally
- reports: HTML execution reports
- conftest.py: Browser setup and teardown
- pytest.ini: Pytest configuration
- requirements.txt: Project dependencies
- .env.example: Sample configuration
- create_excel.py: Excel file generation

## Installation

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Create the environment configuration:

```powershell
Copy-Item .env.example .env
```

Create the test data folder:

```powershell
New-Item -ItemType Directory -Force testdata
```

Generate valid Guru99 demo credentials and run:

```powershell
python create_excel.py
```

Enter the generated User ID and Password.

## Test Execution

Set BROWSER=chrome in the .env file and execute:

```powershell
python -m pytest --html=reports/chrome_report.html --self-contained-html
```

Set BROWSER=edge in the .env file and execute:

```powershell
python -m pytest --html=reports/edge_report.html --self-contained-html
```

## Test Results

| Browser | Total | Passed | Failed | Duration |
|---------|-------|--------|--------|----------|
| Chrome | 5 | 5 | 0 | 57.33 seconds |
| Edge | 5 | 5 | 0 | 69.29 seconds |

Overall Pass Percentage: 100%

## Conclusion

The automation framework successfully validates the
Guru99 Bank application across Chrome and Edge browsers.
All five test cases passed successfully in both browsers.

The framework is reusable, maintainable and supports
external test data and environment configuration.