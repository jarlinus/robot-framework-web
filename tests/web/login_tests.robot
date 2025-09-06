*** Settings ***
Documentation    Modern login tests using page objects
Library          ../../libraries/WebLibrary.py    config_path=../../config/settings.yaml
Library          ../../pages/LoginPage.py
Suite Setup      Setup Test Suite
Suite Teardown   Teardown Test Suite
Test Teardown    Take Screenshot On Failure

*** Variables ***
${BASE_URL}      http://localhost:3000
${BROWSER}       chrome
${VALID_USER}    testuser
${VALID_PASS}    testpass123
${INVALID_USER}  invaliduser
${INVALID_PASS}  wrongpass

*** Test Cases ***
Valid Login Test
    [Documentation]    Test successful login with valid credentials
    [Tags]    login    smoke    positive
    Given User Is On Login Page
    When User Logs In With Valid Credentials
    Then User Should Be Successfully Logged In

Invalid Username Test
    [Documentation]    Test login failure with invalid username
    [Tags]    login    negative
    Given User Is On Login Page
    When User Enters Invalid Username And Valid Password
    Then Error Message Should Be Displayed
    And User Should Remain On Login Page

Invalid Password Test
    [Documentation]    Test login failure with invalid password
    [Tags]    login    negative
    Given User Is On Login Page
    When User Enters Valid Username And Invalid Password
    Then Error Message Should Be Displayed
    And User Should Remain On Login Page

Empty Credentials Test
    [Documentation]    Test login failure with empty credentials
    [Tags]    login    negative    edge-case
    Given User Is On Login Page
    When User Attempts Login With Empty Credentials
    Then Error Message Should Be Displayed
    And User Should Remain On Login Page

Remember Me Functionality Test
    [Documentation]    Test remember me checkbox functionality
    [Tags]    login    functionality
    Given User Is On Login Page
    When User Toggles Remember Me Checkbox
    Then Remember Me Should Be Checked
    When User Logs In With Valid Credentials
    Then User Should Be Successfully Logged In

Forgot Password Link Test
    [Documentation]    Test forgot password link functionality
    [Tags]    login    functionality
    Given User Is On Login Page
    When User Clicks Forgot Password Link
    Then User Should Be Redirected To Password Reset Page

*** Keywords ***
Setup Test Suite
    Open Browser With Config    ${BASE_URL}    ${BROWSER}
    ${login_page}=    Create Login Page    ${GLOBAL_DRIVER}
    Set Suite Variable    ${LOGIN_PAGE}    ${login_page}

Teardown Test Suite
    Close Browser

Create Login Page
    [Arguments]    ${driver}
    ${page}=    Evaluate    LoginPage(driver)    modules=pages.LoginPage
    RETURN    ${page}

User Is On Login Page
    ${LOGIN_PAGE}.navigate_to_login    ${BASE_URL}
    Wait For Element Visible    id:username

User Logs In With Valid Credentials
    ${LOGIN_PAGE}.login    ${VALID_USER}    ${VALID_PASS}

User Enters Invalid Username And Valid Password
    ${LOGIN_PAGE}.enter_username    ${INVALID_USER}
    ${LOGIN_PAGE}.enter_password    ${VALID_PASS}
    ${LOGIN_PAGE}.click_login

User Enters Valid Username And Invalid Password
    ${LOGIN_PAGE}.enter_username    ${VALID_USER}
    ${LOGIN_PAGE}.enter_password    ${INVALID_PASS}
    ${LOGIN_PAGE}.click_login

User Attempts Login With Empty Credentials
    ${LOGIN_PAGE}.enter_username    ${EMPTY}
    ${LOGIN_PAGE}.enter_password    ${EMPTY}
    ${LOGIN_PAGE}.click_login

User Toggles Remember Me Checkbox
    ${LOGIN_PAGE}.toggle_remember_me

User Clicks Forgot Password Link
    ${LOGIN_PAGE}.click_forgot_password

User Should Be Successfully Logged In
    Wait For Element Visible    id:dashboard
    Location Should Contain    /dashboard

Error Message Should Be Displayed
    ${is_visible}=    ${LOGIN_PAGE}.is_error_message_visible
    Should Be True    ${is_visible}
    ${error_msg}=    ${LOGIN_PAGE}.get_error_message
    Should Not Be Empty    ${error_msg}

User Should Remain On Login Page
    Location Should Contain    /login

Remember Me Should Be Checked
    ${is_checked}=    ${LOGIN_PAGE}.is_remember_me_checked
    Should Be True    ${is_checked}

User Should Be Redirected To Password Reset Page
    Wait For Element Visible    id:reset-form
    Location Should Contain    /reset-password