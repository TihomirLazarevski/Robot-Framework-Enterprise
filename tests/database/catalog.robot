*** Settings ***
Resource       ../../resources/keywords/api.resource
Library        ../../libraries/DataQuality.py
Suite Setup    Create Catalog Session
Suite Teardown    Delete All Sessions

*** Test Cases ***
Database Records Meet Contract
    [Tags]    database
    ${rows}=    Read Catalog    ${DB_PATH}
    Validate Product Contract    ${rows}
    Length Should Be    ${rows}    3

API Matches Persisted Records
    [Tags]    database    integration
    ${rows}=    Read Catalog    ${DB_PATH}
    ${products}=    Get Catalog Products
    Should Be Equal    ${rows}    ${products}
