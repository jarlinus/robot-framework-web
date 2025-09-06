# Robot Framework Web Testing Framework 2.0

[![CI](https://github.com/your-org/robot-framework-web/workflows/Robot%20Framework%20Web%20Tests/badge.svg)](https://github.com/your-org/robot-framework-web/actions)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://python.org)
[![Robot Framework](https://img.shields.io/badge/Robot%20Framework-6.1%2B-green.svg)](https://robotframework.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A modern, comprehensive Robot Framework web testing framework with enhanced capabilities, best practices, and modern tooling.

## ✨ Features

- 🚀 **Modern Architecture**: Built with Python 3.8+ and latest Robot Framework
- 🌐 **Multi-Browser Support**: Chrome, Firefox, Edge, Safari, and Playwright
- 📱 **Responsive Testing**: Mobile and tablet viewport testing
- 🔧 **Page Object Model**: Clean, maintainable page objects
- 🌍 **Environment Management**: YAML-based configuration for multiple environments  
- 🔐 **Authentication Support**: Multiple auth methods (Basic, Bearer, API Key)
- 📊 **Rich Reporting**: Built-in reporting with screenshots and logs
- ⚡ **Parallel Execution**: Run tests in parallel with Pabot
- 🔄 **CI/CD Ready**: GitHub Actions workflows included
- 🛡️ **Security Scanning**: Bandit security analysis
- 📝 **Type Hints**: Full type hint support with MyPy
- 🎯 **Modern Testing**: API testing, visual testing, accessibility testing

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/your-org/robot-framework-web.git
cd robot-framework-web

# Install dependencies
pip install -r requirements.txt

# Install the package in development mode
pip install -e .[dev]

# Install pre-commit hooks (optional but recommended)
pre-commit install
```

### Basic Usage

#### Web Testing
```robot
*** Settings ***
Library    libraries/WebLibrary.py
Suite Setup    Open Browser With Config    https://example.com    chrome

*** Test Cases ***
Simple Web Test
    Wait For Element Visible    id:main-content
    Wait And Click Element      id:login-button
    Wait And Input Text         id:username    testuser
    Take Screenshot On Failure
```

#### API Testing
```robot
*** Settings ***
Library    libraries/APILibrary.py

*** Test Cases ***
API Test Example
    Set API Base URL           https://api.example.com
    Set API Authentication     bearer    token=your-token
    Send GET Request          /users
    Verify Response Status    200
    Verify Response Contains  users
```

### Command Line Interface

```bash
# Run all tests
rfweb run

# Run specific test suite
rfweb run --tests tests/web/login_tests.robot

# Run with specific browser
rfweb run --browser firefox --env staging

# Run tests in parallel
rfweb run --parallel --processes 4

# Setup new project
rfweb setup
```

## 📁 Project Structure

```
robot-framework-web/
├── 📁 libraries/           # Custom Robot Framework libraries
│   ├── WebLibrary.py      # Enhanced web testing library
│   ├── APILibrary.py      # REST API testing library
│   └── cli.py             # Command line interface
├── 📁 pages/              # Page Object Model
│   ├── BasePage.py        # Base page class
│   └── LoginPage.py       # Example login page
├── 📁 tests/              # Test suites
│   ├── 📁 web/            # Web UI tests
│   ├── 📁 api/            # API tests
│   └── 📁 integration/    # Integration tests
├── 📁 resources/          # Shared resources
│   ├── 📁 keywords/       # Custom keywords
│   └── 📁 variables/      # Test data and variables
├── 📁 config/             # Configuration files
│   └── settings.yaml      # Environment settings
├── 📁 reports/            # Test reports and screenshots
├── 📁 .github/workflows/  # CI/CD pipelines
└── 📄 requirements.txt    # Python dependencies
```

## ⚙️ Configuration

### Environment Configuration (`config/settings.yaml`)

```yaml
browser:
  default: chrome
  headless: false
  window_size: "1920x1080"

environments:
  local:
    base_url: "http://localhost:3000"
    api_url: "http://localhost:3000/api"
  staging:
    base_url: "https://staging.example.com"
    api_url: "https://api-staging.example.com"

timeouts:
  element_wait: 10
  page_load: 30
  api_request: 30
```

### Environment Variables (`.env`)

```bash
# Copy .env.example to .env and update values
BROWSER=chrome
HEADLESS=false
TEST_ENV=local
ADMIN_PASSWORD=secure_password
API_KEY=your_api_key
```

## 🧪 Testing

### Running Tests

```bash
# Basic test execution
robot tests/

# Run specific test suite
robot tests/web/login_tests.robot

# Run with tags
robot --include smoke tests/
robot --exclude slow tests/

# Run with variables
robot --variable BROWSER:firefox --variable HEADLESS:true tests/

# Parallel execution
pabot --processes 4 tests/
```

### Test Organization

Tests are organized by type and functionality:

- **Web Tests** (`tests/web/`): UI automation tests
- **API Tests** (`tests/api/`): REST API testing
- **Integration Tests** (`tests/integration/`): End-to-end scenarios

### Page Objects

The framework uses the Page Object Model for maintainable web tests:

```python
class LoginPage(BasePage):
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    
    def login(self, username: str, password: str):
        self.input_text(self.USERNAME_FIELD, username)
        self.input_text(self.PASSWORD_FIELD, password)
        self.click_element(self.LOGIN_BUTTON)
```

## 🔧 Development

### Code Quality

The framework includes comprehensive code quality tools:

```bash
# Format code
black .

# Lint code
flake8 libraries/ pages/

# Type checking
mypy libraries/ pages/

# Security scan
bandit -r libraries/ pages/

# Run all pre-commit hooks
pre-commit run --all-files
```

### Testing the Framework

```bash
# Run unit tests
pytest tests/unit/

# Run with coverage
pytest --cov=libraries --cov=pages tests/unit/

# Validate Robot Framework syntax
robot --dryrun tests/
```

## 📊 Reporting

### Built-in Reports

Robot Framework generates comprehensive reports:
- `report.html`: Test execution report
- `log.html`: Detailed test log
- `output.xml`: Machine-readable results

### Enhanced Reporting

Optional enhanced reporting with:
- **Allure Reports**: Beautiful, interactive reports
- **ReportPortal**: Real-time test reporting and analytics
- **Custom Screenshots**: Automatic failure screenshots

```bash
# Generate Allure report
allure generate reports/allure-results --clean -o reports/allure-report
allure serve reports/allure-results
```

## 🚀 CI/CD Integration

### GitHub Actions

The framework includes comprehensive GitHub Actions workflows:

- **Code Quality**: Linting, formatting, type checking
- **Testing**: Unit tests, integration tests, parallel execution
- **Security**: Dependency scanning, security analysis
- **Reporting**: Test result publishing, artifact management

### Custom CI/CD

Easily integrate with other CI/CD systems:

```bash
# Jenkins, GitLab CI, Azure DevOps, etc.
pip install -r requirements.txt
robot --outputdir reports tests/
```

## 📈 Advanced Features

### Parallel Testing

```bash
# Run tests in parallel
pabot --processes 4 --outputdir reports tests/

# Parallel with custom configuration
pabot --pabotlib --processes 4 tests/
```

### Browser Management

```python
# Multiple browser support
Open Browser With Config    ${URL}    chrome
Open Browser With Config    ${URL}    firefox
Open Browser With Config    ${URL}    playwright-chromium
```

### API Testing

```robot
*** Test Cases ***
Advanced API Test
    Set API Base URL           ${API_URL}
    Set API Authentication     bearer    token=${TOKEN}
    ${response}=    Send POST Request    /users    json_data=${USER_DATA}
    Verify Response Status     201
    Verify JSON Schema         ${USER_SCHEMA}
    ${user_id}=    Get Response JSON Value    id
```

### Data-Driven Testing

```robot
*** Test Cases ***
Login With Multiple Users
    [Template]    Login Test Template
    ${ADMIN_USER}      ${ADMIN_PASS}     success
    ${REGULAR_USER}    ${REGULAR_PASS}   success
    ${INVALID_USER}    ${INVALID_PASS}   failure
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/robot-framework-web.git
cd robot-framework-web

# Install in development mode
pip install -e .[dev]

# Install pre-commit hooks
pre-commit install

# Run tests
pytest tests/unit/
robot --dryrun tests/
```

## 📚 Documentation

- [Robot Framework User Guide](https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html)
- [Selenium Library Documentation](https://robotframework.org/SeleniumLibrary/)
- [API Testing Guide](docs/api-testing.md)
- [Page Object Model Guide](docs/page-objects.md)
- [CI/CD Integration Guide](docs/ci-cd.md)

## 🆘 Support

- 📖 [Documentation](https://robot-framework-web.readthedocs.io/)
- 🐛 [Issue Tracker](https://github.com/your-org/robot-framework-web/issues)
- 💬 [Discussions](https://github.com/your-org/robot-framework-web/discussions)
- 📧 [Email Support](mailto:support@robotframework-web.com)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Robot Framework](https://robotframework.org/) team for the excellent testing framework
- [Selenium](https://selenium.dev/) project for web automation capabilities
- [Playwright](https://playwright.dev/) for modern browser automation
- All contributors who help improve this framework

## 📋 Changelog

See [CHANGELOG.md](CHANGELOG.md) for a detailed history of changes.

---

**Made with ❤️ by the Robot Framework Web Team**
