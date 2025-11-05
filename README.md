# Twitch Test UI

Automated UI testing framework for streaming platform using Playwright and Python.

## Overview

This project implements end-to-end UI tests for a streaming platform (Twitch) using the Page Object Model (POM) design pattern with Playwright. The framework is designed for mobile viewport testing and includes Allure reporting integration.

## Demo

Here's a demonstration of the automated test execution:

![Test Execution Demo](demo.gif)

The demo shows the complete test flow:
1. Opening the search page
2. Searching for a game (StarCraft II)
3. Scrolling through results
4. Opening a stream
5. Verifying the stream is playing
6. Capturing a screenshot

## Repository Structure

The project follows a layered architecture with clear separation of concerns:

```
sporty_test_ui/
├── pages/                          # Page Object Model implementation
│   ├── base_page.py               # Base page with common functionality
│   ├── main_page.py               # Main page object
│   ├── search_page.py             # Search page object
│   ├── stream_page.py             # Stream page object
│   ├── components/                # Reusable UI components
│   │   ├── base_components/       # Base component implementations
│   │   │   ├── base_component.py  # Base component class
│   │   │   ├── button.py          # Button component
│   │   │   └── input.py           # Input component
│   │   └── banners/               # Banner components
│   │       └── cookies_banner.py  # Cookies consent banner
│   └── screens/                   # Locator objects for pages
│       ├── main_screen.py         # Main screen elements
│       ├── search_screen.py       # Search screen elements
│       └── stream_screen.py       # Stream screen elements
├── tests/                         # Test files
│   ├── conftest.py               # Test fixtures and configuration
│   └── test_search_game_and_open_stream.py
├── settings/                      # Test configuration and data
│   └── tests/
│       └── search_game_and_open_stream.py
├── conftest.py                    # Global pytest configuration
├── pytest.ini                     # Pytest settings
├── requirements.txt               # Python dependencies
└── allure-results/               # Allure test results (generated)
```

### Architecture Layers

#### 1. Components Layer (`pages/components/`)

Reusable UI components that represent atomic elements:
- **Base Components**: Generic UI elements (Button, Input, etc.)
- **Banners**: Specialized components like cookie consent banners
- Each component encapsulates element locators and basic interactions

#### 2. Screens Layer (`pages/screens/`)

Screen-specific element definitions:
- Contains locators and element accessors for specific screens
- Keeps locator logic separate from page business logic
- Each screen class corresponds to a distinct UI view

#### 3. Pages Layer (`pages/`)

High-level page objects implementing business logic:
- **BasePage**: Common functionality (navigation, scrolling, screenshots)
- **MainPage**: Main landing page actions
- **SearchPage**: Search functionality
- **StreamPage**: Stream playback verification
- Uses composition to include Screen and Component objects

#### 4. Tests Layer (`tests/`)

Test scenarios using page objects:
- Fixtures for test setup and teardown
- Parametrized tests for data-driven testing
- Allure step decorators for detailed reporting

#### 5. Settings Layer (`settings/`)

Test data and configuration:
- Centralized test data management
- Easy modification of test parameters

## Key Features

- **Page Object Model**: Clean separation between test logic and page structure
- **Component-Based Architecture**: Reusable UI components
- **Allure Reporting**: Rich test reports with screenshots on failure
- **Mobile Testing**: Configured for mobile viewport
- **Auto-handling**: Automatic banner closing handling
- **Parametrized Tests**: Data-driven test execution

## Installation

### Prerequisites

- Python 3.8+
- pip

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd sporty_test_ui
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install Playwright browsers:
```bash
playwright install chromium
```

## Running Tests

### Run all tests:
```bash
pytest
```

### Run specific test:
```bash
pytest tests/test_search_game_and_open_stream.py
```

### Run in headless mode:
```bash
pytest --headed=false
```

### Generate Allure report:
```bash
# Run tests
pytest

# Generate and open report
allure serve allure-results
```

## Configuration

### pytest.ini

- `base_url`: Base URL for the application (https://www.twitch.tv/)
- `--alluredir`: Directory for Allure results
- `--headed`: Run browser in headed mode (visible)

### Browser Configuration

Browser settings are configured in `tests/conftest.py`:
- Device: iPhone 14 viewport
- Browser: Chrome 
