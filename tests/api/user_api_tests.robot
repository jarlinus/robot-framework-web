*** Settings ***
Documentation    Modern API tests for user management
Library          ../../libraries/APILibrary.py    config_path=../../config/settings.yaml
Suite Setup      Setup API Tests
Suite Teardown   Teardown API Tests

*** Variables ***
${API_BASE_URL}    http://localhost:3000/api
${TEST_USER_ID}    ${EMPTY}

*** Test Cases ***
Get All Users Test
    [Documentation]    Test retrieving all users from the API
    [Tags]    api    users    smoke    get
    When Send GET Request    /users
    Then Verify Response Status    200
    And Verify Response Contains    users
    And Verify Users JSON Schema

Get Single User Test
    [Documentation]    Test retrieving a single user by ID
    [Tags]    api    users    get
    Given A Test User Exists
    When Send GET Request    /users/${TEST_USER_ID}
    Then Verify Response Status    200
    And Verify Response Contains    "id": ${TEST_USER_ID}
    And Verify Single User JSON Schema

Create New User Test
    [Documentation]    Test creating a new user via API
    [Tags]    api    users    post    create
    Given Valid User Data
    When Send POST Request    /users    json_data=${USER_DATA}
    Then Verify Response Status    201
    And Store Created User ID
    And Verify Response Contains    "name": "John Doe"

Update User Test
    [Documentation]    Test updating an existing user
    [Tags]    api    users    put    update
    Given A Test User Exists
    And Updated User Data
    When Send PUT Request    /users/${TEST_USER_ID}    json_data=${UPDATED_DATA}
    Then Verify Response Status    200
    And Verify Response Contains    "name": "Jane Doe"

Delete User Test
    [Documentation]    Test deleting a user
    [Tags]    api    users    delete
    Given A Test User Exists
    When Send DELETE Request    /users/${TEST_USER_ID}
    Then Verify Response Status    204

User Not Found Test
    [Documentation]    Test error handling for non-existent user
    [Tags]    api    users    negative    error-handling
    When Send GET Request    /users/99999
    Then Verify Response Status    404
    And Verify Response Contains    "error": "User not found"

Invalid User Data Test
    [Documentation]    Test error handling for invalid user data
    [Tags]    api    users    negative    validation
    Given Invalid User Data
    When Send POST Request    /users    json_data=${INVALID_DATA}
    Then Verify Response Status    400
    And Verify Response Contains    "error"

Authentication Required Test
    [Documentation]    Test that protected endpoints require authentication
    [Tags]    api    security    authentication
    # Clear authentication
    Set API Headers    {}
    When Send POST Request    /users    json_data={"name": "Test"}
    Then Verify Response Status    401
    And Verify Response Contains    "error": "Authentication required"

Rate Limiting Test
    [Documentation]    Test API rate limiting (if implemented)
    [Tags]    api    rate-limit    performance
    FOR    ${i}    IN RANGE    10
        Send GET Request    /users
        ${status}=    Get Response Status
        Exit For Loop If    ${status} == 429
    END
    # Note: This test assumes rate limiting is implemented

*** Keywords ***
Setup API Tests
    Set API Base URL    ${API_BASE_URL}
    Set API Headers    {"Content-Type": "application/json", "Accept": "application/json"}
    Set API Authentication    bearer    token=test-token-123

Teardown API Tests
    # Clean up any test data if needed
    Run Keyword And Ignore Error    Cleanup Test User

A Test User Exists
    ${user_data}=    Create Dictionary    name=Test User    email=test@example.com    age=30
    Send POST Request    /users    json_data=${user_data}
    Verify Response Status    201
    ${user_id}=    Get Response JSON Value    id
    Set Test Variable    ${TEST_USER_ID}    ${user_id}

Valid User Data
    ${user_data}=    Create Dictionary    
    ...    name=John Doe    
    ...    email=john.doe@example.com    
    ...    age=25    
    ...    department=Engineering
    Set Test Variable    ${USER_DATA}    ${user_data}

Updated User Data
    ${updated_data}=    Create Dictionary    
    ...    name=Jane Doe    
    ...    email=jane.doe@example.com    
    ...    age=26    
    ...    department=Product
    Set Test Variable    ${UPDATED_DATA}    ${updated_data}

Invalid User Data
    ${invalid_data}=    Create Dictionary    
    ...    name=${EMPTY}    
    ...    email=invalid-email    
    ...    age=-5
    Set Test Variable    ${INVALID_DATA}    ${invalid_data}

Store Created User ID
    ${user_id}=    Get Response JSON Value    id
    Set Test Variable    ${TEST_USER_ID}    ${user_id}

Get Response Status
    ${response}=    Get Last Response
    RETURN    ${response.status_code}

Verify Users JSON Schema
    ${schema}=    Create Dictionary
    ...    type=object
    ...    properties=${CREATE_DICTIONARY}
    ...    required=@{EMPTY}
    
    ${properties}=    Create Dictionary
    ...    users=${CREATE_DICTIONARY}
    
    ${users_schema}=    Create Dictionary
    ...    type=array
    ...    items=${CREATE_DICTIONARY}
    
    ${user_item}=    Create Dictionary
    ...    type=object
    ...    properties=${CREATE_DICTIONARY}
    ...    required=@{["id", "name", "email"]}
    
    ${user_props}=    Create Dictionary
    ...    id=${CREATE_DICTIONARY}
    ...    name=${CREATE_DICTIONARY}
    ...    email=${CREATE_DICTIONARY}
    
    ${id_schema}=    Create Dictionary    type=integer
    ${name_schema}=    Create Dictionary    type=string
    ${email_schema}=    Create Dictionary    type=string
    
    Set To Dictionary    ${user_props}    id=${id_schema}    name=${name_schema}    email=${email_schema}
    Set To Dictionary    ${user_item}    properties=${user_props}
    Set To Dictionary    ${users_schema}    items=${user_item}
    Set To Dictionary    ${properties}    users=${users_schema}
    Set To Dictionary    ${schema}    properties=${properties}
    
    Verify JSON Schema    ${schema}

Verify Single User JSON Schema
    ${schema}=    Create Dictionary
    ...    type=object
    ...    properties=${CREATE_DICTIONARY}
    ...    required=@{["id", "name", "email"]}
    
    ${properties}=    Create Dictionary
    ...    id=${CREATE_DICTIONARY}
    ...    name=${CREATE_DICTIONARY}
    ...    email=${CREATE_DICTIONARY}
    
    ${id_schema}=    Create Dictionary    type=integer
    ${name_schema}=    Create Dictionary    type=string
    ${email_schema}=    Create Dictionary    type=string
    
    Set To Dictionary    ${properties}    id=${id_schema}    name=${name_schema}    email=${email_schema}
    Set To Dictionary    ${schema}    properties=${properties}
    
    Verify JSON Schema    ${schema}

Cleanup Test User
    Run Keyword If    '${TEST_USER_ID}' != '${EMPTY}'    
    ...    Run Keywords
    ...    Send DELETE Request    /users/${TEST_USER_ID}    AND
    ...    Run Keyword And Ignore Error    Verify Response Status    204