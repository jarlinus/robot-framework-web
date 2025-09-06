*** Variables ***
# Test Environment URLs
${LOCAL_BASE_URL}       http://localhost:3000
${LOCAL_API_URL}        http://localhost:3000/api
${STAGING_BASE_URL}     https://staging.example.com
${STAGING_API_URL}      https://api-staging.example.com
${PROD_BASE_URL}        https://example.com
${PROD_API_URL}         https://api.example.com

# Browser Configuration
${DEFAULT_BROWSER}      chrome
${HEADLESS_MODE}        false
${BROWSER_WIDTH}        1920
${BROWSER_HEIGHT}       1080
${IMPLICIT_WAIT}        10
${PAGE_LOAD_TIMEOUT}    30

# Test User Credentials
${ADMIN_USERNAME}       admin
${ADMIN_PASSWORD}       admin123
${TEST_USERNAME}        testuser
${TEST_PASSWORD}        testpass123
${INVALID_USERNAME}     invaliduser
${INVALID_PASSWORD}     wrongpassword

# Test Timeouts (seconds)
${SHORT_TIMEOUT}        5
${MEDIUM_TIMEOUT}       10
${LONG_TIMEOUT}         30
${API_TIMEOUT}          30

# Common Test Data
${TEST_EMAIL}           test@example.com
${TEST_PHONE}           +1-555-0123
${TEST_ADDRESS}         123 Test Street, Test City, TC 12345
${TEST_COMPANY}         Test Company Inc.

# API Test Data
${API_CONTENT_TYPE}     application/json
${API_ACCEPT_TYPE}      application/json
${TEST_API_KEY}         test-api-key-123
${TEST_AUTH_TOKEN}      test-bearer-token-456

# Form Test Data
&{VALID_USER_DATA}      name=John Doe    email=john.doe@example.com    age=30    department=Engineering
&{INVALID_USER_DATA}    name=${EMPTY}    email=invalid-email    age=-5    department=${EMPTY}
&{UPDATE_USER_DATA}     name=Jane Smith    email=jane.smith@example.com    age=32    department=Product

# Locators - Login Page
${LOGIN_USERNAME_FIELD}     id:username
${LOGIN_PASSWORD_FIELD}     id:password
${LOGIN_SUBMIT_BUTTON}      id:login-button
${LOGIN_ERROR_MESSAGE}      css:.error-message
${FORGOT_PASSWORD_LINK}     link:Forgot Password?
${REMEMBER_ME_CHECKBOX}     id:remember-me

# Locators - Dashboard
${DASHBOARD_HEADER}         id:dashboard-header
${USER_MENU}                id:user-menu
${LOGOUT_BUTTON}            id:logout-button
${NAVIGATION_MENU}          css:.nav-menu

# Locators - User Management
${USER_LIST_TABLE}          id:user-list
${ADD_USER_BUTTON}          id:add-user-btn
${USER_FORM}                id:user-form
${SAVE_USER_BUTTON}         id:save-user-btn
${DELETE_USER_BUTTON}       css:.delete-user-btn
${EDIT_USER_BUTTON}         css:.edit-user-btn

# API Endpoints
${USERS_ENDPOINT}           /users
${LOGIN_ENDPOINT}           /auth/login
${LOGOUT_ENDPOINT}          /auth/logout
${PROFILE_ENDPOINT}         /profile

# Test Tags
@{SMOKE_TAGS}               smoke    critical
@{REGRESSION_TAGS}          regression    full
@{API_TAGS}                 api    backend
@{UI_TAGS}                  ui    frontend
@{INTEGRATION_TAGS}         integration    e2e

# Error Messages
${LOGIN_ERROR_MSG}          Invalid username or password
${REQUIRED_FIELD_MSG}       This field is required
${EMAIL_FORMAT_MSG}         Please enter a valid email address
${PASSWORD_LENGTH_MSG}      Password must be at least 8 characters
${SERVER_ERROR_MSG}         Internal server error occurred

# Success Messages
${LOGIN_SUCCESS_MSG}        Login successful
${USER_CREATED_MSG}         User created successfully
${USER_UPDATED_MSG}         User updated successfully
${USER_DELETED_MSG}         User deleted successfully

# File Paths
${CONFIG_PATH}              config/settings.yaml
${TEST_DATA_PATH}           resources/test_data/
${SCREENSHOT_PATH}          reports/screenshots/
${REPORT_PATH}              reports/

# Mobile Devices for Responsive Testing
@{MOBILE_DEVICES}           iPhone X    iPhone 12    Galaxy S9    iPad    Galaxy Tab

# Database Test Data (if needed)
${DB_HOST}                  localhost
${DB_PORT}                  5432
${DB_NAME}                  testdb
${DB_USER}                  testuser
${DB_PASSWORD}              testpass

# Performance Test Thresholds
${PAGE_LOAD_THRESHOLD}      3    # seconds
${API_RESPONSE_THRESHOLD}   1    # seconds
${ELEMENT_LOAD_THRESHOLD}   2    # seconds

# Feature Flags
${ENABLE_API_TESTING}       true
${ENABLE_VISUAL_TESTING}    false
${ENABLE_A11Y_TESTING}      false
${ENABLE_PERFORMANCE_TESTING}    false

# Reporting Configuration
${LOG_LEVEL}                INFO
${REPORT_TITLE}             Robot Framework Web Test Report
${REPORT_BACKGROUND}        #ffffff
${SUITE_STAT_LEVEL}         2

# Parallel Execution
${PARALLEL_PROCESSES}       4
${PARALLEL_ENABLED}         false

# Browser Capabilities (for advanced configurations)
&{CHROME_OPTIONS}           headless=${HEADLESS_MODE}    
...                         disable-gpu=true    
...                         no-sandbox=true    
...                         disable-dev-shm-usage=true

&{FIREFOX_OPTIONS}          headless=${HEADLESS_MODE}    
...                         disable-gpu=true

# Test Environment Specific Variables
&{LOCAL_ENV}                base_url=${LOCAL_BASE_URL}    
...                         api_url=${LOCAL_API_URL}    
...                         db_host=localhost

&{STAGING_ENV}              base_url=${STAGING_BASE_URL}    
...                         api_url=${STAGING_API_URL}    
...                         db_host=staging-db.example.com

&{PROD_ENV}                 base_url=${PROD_BASE_URL}    
...                         api_url=${PROD_API_URL}    
...                         db_host=prod-db.example.com