*** Settings ***
Documentation    Common keywords for Robot Framework Web Testing
Library          ../../libraries/WebLibrary.py
Library          ../../libraries/APILibrary.py

*** Keywords ***
# Browser Management Keywords
Open Modern Browser
    [Documentation]    Open browser with modern configuration and best practices
    [Arguments]    ${url}    ${browser}=chrome    ${headless}=false
    Set Test Variable    ${BROWSER}    ${browser}
    Set Test Variable    ${HEADLESS}    ${headless}
    Open Browser With Config    ${url}    ${browser}
    Maximize Browser Window

Setup Test Environment
    [Documentation]    Setup test environment with configuration
    [Arguments]    ${environment}=local
    ${config}=    Load Test Configuration    ${environment}
    Set Suite Variable    ${TEST_CONFIG}    ${config}
    Set Suite Variable    ${BASE_URL}    ${config['base_url']}
    Set Suite Variable    ${API_URL}    ${config['api_url']}

Load Test Configuration
    [Documentation]    Load configuration for specified environment
    [Arguments]    ${environment}
    ${config_path}=    Set Variable    ${CURDIR}/../../config/settings.yaml
    ${config}=    Load YAML Configuration    ${config_path}
    ${env_config}=    Get From Dictionary    ${config['environments']}    ${environment}
    RETURN    ${env_config}

# Wait and Interaction Keywords
Wait And Verify Element
    [Documentation]    Wait for element and verify it's visible
    [Arguments]    ${locator}    ${timeout}=10
    Wait For Element Visible    ${locator}    ${timeout}
    Element Should Be Visible    ${locator}

Safe Click Element
    [Documentation]    Safely click element with retry logic
    [Arguments]    ${locator}    ${timeout}=10    ${retry_count}=3
    FOR    ${i}    IN RANGE    ${retry_count}
        ${status}    ${message}=    Run Keyword And Ignore Error    
        ...    Wait And Click Element    ${locator}    ${timeout}
        Exit For Loop If    '${status}' == 'PASS'
        Sleep    1s
    END
    Should Be Equal    ${status}    PASS    Failed to click element after ${retry_count} attempts: ${message}

Safe Input Text
    [Documentation]    Safely input text with verification
    [Arguments]    ${locator}    ${text}    ${timeout}=10
    Wait And Input Text    ${locator}    ${text}    timeout=${timeout}
    ${actual_value}=    Get Element Attribute    ${locator}    value
    Should Be Equal    ${actual_value}    ${text}    Text input verification failed

# Screenshot and Debugging Keywords
Take Debug Screenshot
    [Documentation]    Take screenshot with timestamp for debugging
    ${timestamp}=    Get Current Date    result_format=%Y%m%d_%H%M%S
    ${screenshot_name}=    Set Variable    debug_${timestamp}.png
    Capture Page Screenshot    ${screenshot_name}
    Log    Debug screenshot saved: ${screenshot_name}

Take Screenshot On Keyword Failure
    [Documentation]    Take screenshot when keyword fails
    Run Keyword If Test Failed    Take Debug Screenshot

# Data Management Keywords
Generate Test Data
    [Documentation]    Generate test data using Faker
    [Arguments]    ${data_type}
    ${faker}=    Evaluate    __import__('faker').Faker()
    ${data}=    Run Keyword If    '${data_type}' == 'user'    Generate User Data    ${faker}
    ...    ELSE IF    '${data_type}' == 'email'    Evaluate    ${faker}.email()
    ...    ELSE IF    '${data_type}' == 'name'    Evaluate    ${faker}.name()
    ...    ELSE IF    '${data_type}' == 'phone'    Evaluate    ${faker}.phone_number()
    ...    ELSE    Fail    Unsupported data type: ${data_type}
    RETURN    ${data}

Generate User Data
    [Documentation]    Generate complete user data
    [Arguments]    ${faker}
    ${user_data}=    Create Dictionary
    ...    name=${faker.name()}
    ...    email=${faker.email()}
    ...    phone=${faker.phone_number()}
    ...    address=${faker.address()}
    ...    company=${faker.company()}
    RETURN    ${user_data}

# API Helper Keywords
Setup API Session
    [Documentation]    Setup API session with authentication
    [Arguments]    ${base_url}    ${auth_token}=${EMPTY}
    Set API Base URL    ${base_url}
    Set API Headers    {"Content-Type": "application/json", "Accept": "application/json"}
    Run Keyword If    '${auth_token}' != '${EMPTY}'    
    ...    Set API Authentication    bearer    token=${auth_token}

Verify API Response
    [Documentation]    Verify API response with common checks
    [Arguments]    ${expected_status}    ${expected_content}=${EMPTY}
    Verify Response Status    ${expected_status}
    Run Keyword If    '${expected_content}' != '${EMPTY}'    
    ...    Verify Response Contains    ${expected_content}

# Environment and Configuration Keywords
Get Environment Variable With Default
    [Documentation]    Get environment variable with fallback default
    [Arguments]    ${var_name}    ${default_value}
    ${value}=    Get Environment Variable    ${var_name}    ${default_value}
    RETURN    ${value}

Load YAML Configuration
    [Documentation]    Load configuration from YAML file
    [Arguments]    ${config_path}
    ${config}=    Evaluate    
    ...    __import__('yaml').safe_load(open('${config_path}'))    
    ...    modules=yaml
    RETURN    ${config}

# Reporting Keywords
Log Test Info
    [Documentation]    Log test information for better reporting
    [Arguments]    ${message}    ${level}=INFO
    ${test_name}=    Get Variable Value    ${TEST NAME}    Unknown Test
    ${timestamp}=    Get Current Date
    Log    [${timestamp}] ${test_name}: ${message}    ${level}

Start Test Timer
    [Documentation]    Start timer for test performance measurement
    ${start_time}=    Get Current Date    result_format=epoch
    Set Test Variable    ${TEST_START_TIME}    ${start_time}

Stop Test Timer And Log
    [Documentation]    Stop timer and log test execution time
    ${end_time}=    Get Current Date    result_format=epoch
    ${duration}=    Evaluate    ${end_time} - ${TEST_START_TIME}
    Log Test Info    Test execution time: ${duration} seconds

# Cleanup Keywords
Cleanup Test Data
    [Documentation]    Generic cleanup for test data
    [Arguments]    @{cleanup_actions}
    FOR    ${action}    IN    @{cleanup_actions}
        Run Keyword And Ignore Error    ${action}
    END

# Mobile and Responsive Testing Keywords
Set Mobile Viewport
    [Documentation]    Set mobile viewport for responsive testing
    [Arguments]    ${device}=iPhone X
    ${viewports}=    Create Dictionary
    ...    iPhone X=375,812
    ...    iPad=768,1024
    ...    Galaxy S9=360,740
    ${viewport}=    Get From Dictionary    ${viewports}    ${device}
    ${width}    ${height}=    Split String    ${viewport}    ,
    Set Window Size    ${width}    ${height}

Test Responsive Design
    [Documentation]    Test responsive design across different viewports
    [Arguments]    @{devices}
    FOR    ${device}    IN    @{devices}
        Set Mobile Viewport    ${device}
        Log Test Info    Testing on ${device} viewport
        Sleep    1s    # Allow time for responsive changes
        Take Debug Screenshot
    END