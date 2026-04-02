# QA Automation Assignment – TMDB Discover

## Overview

This project is an automated test framework built using Playwright (Python) and Pytest to validate the TMDB Discover application.

The framework covers:
- UI functional testing
- API validation
- Logging and reporting
- Edge case handling
- Defect identification

---

## Tech Stack

- Python 3.x
- Playwright (Python)
- Pytest
- Allure Reports
- Python logging module

---

## Project Structure
```
tests/
├── api/
│ └── test_movies_api.py
├── ui/
│ ├── test_homepage.py
│ ├── test_filter_category.py
│ ├── test_pagination.py
│ └── test_discover_filters.py
utilities/
└── logger.py
conftest.py
README.md
requirements.txt
```
---

## How to Run Tests

### Install dependencies
```
pip install -r requirements.txt
```
### Install Playwright browsers
```
playwright install
```
### Run all tests
```
pytest -v
```
### Run with HTML report
```
pytest -v --html=reports/report.html --self-contained-html
```

---

## Allure Reporting Setup

### Install Allure

Download Allure from:
https://docs.qameta.io/allure/

Extract the archive and add the `bin` folder to your system PATH.

### Generate Allure results
```
pytest --alluredir=allure-results
```
### View Report
```
allure serve allure-results
```

---

## Test Coverage

### UI Tests

- Homepage load validation
- Category filters (Popular, Top Rated)
- Discover panel filters (Type, Year, Rating)
- Search functionality
- Pagination (navigation and edge cases)

### API Tests

- API response validation
- Unauthorized access validation

---

## Test Strategy

- Focus on critical user workflows
- Include both positive and negative scenarios
- Handle dynamic UI behavior using conditional checks
- Avoid hardcoded values where possible

---

## Test Design Techniques

- Functional testing
- Boundary testing (pagination)
- Negative testing (API unauthorized access)
- Exploratory testing (defect discovery)

---

## Design Approach

- Modular structure (UI and API separation)
- Reusable fixtures via conftest.py
- Centralized logging utility
- Automatic screenshots using pytest hooks

---

## Defects Found

### 1. Pagination Next Button Issue

- Standard click interaction is unreliable
- Requires keyboard interaction

Severity: Medium

---

### 2. Top Rated Filter Issue

- Incorrect content displayed initially

Severity: Medium

---

### 3. Pagination Error Handling Issue

- Error appears after multiple pages without clear boundary

Severity: Medium

---

### 4. Retry Button Not Functional

- Clicking Retry does not reload results
- No API call is triggered

Expected:
Retry should reload data

Actual:
No action observed

Severity: High

---

### 5. Search Navigation Issue

- No option to return to homepage after performing search

Steps:
1. Open application
2. Click SEARCH
3. Enter query and press Enter

Expected:
User should be able to return to homepage

Actual:
User remains stuck on search results page

Severity: Medium

---

## Logging

- Implemented using Python logging module
- Logs include:
  - Test start and end
  - Step execution
  - Key values

Logs are stored in the `logs` folder.

---

## Screenshots

- Captured automatically:
  - Before test
  - After test
  - On failure

Attached in Allure reports.

---

## CI Integration Approach

The framework can be integrated with CI tools such as GitHub Actions or Jenkins:

- Install dependencies
- Run tests using pytest
- Generate Allure results
- Publish reports as artifacts

---

## Notes

- The application has dynamic UI behavior, especially in pagination and filters
- Tests include conditional validations to handle such scenarios

