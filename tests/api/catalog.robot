*** Settings ***
Resource       ../../resources/keywords/api.resource
Library        ../../libraries/DataQuality.py
Library        Collections
Suite Setup    Create Catalog Session
Suite Teardown    Delete All Sessions

*** Test Cases ***
Catalog Contract Is Valid
    [Tags]    smoke    api
    ${products}=    Get Catalog Products
    Validate Product Contract    ${products}
    Length Should Be    ${products}    3

Search Returns Matching Product
    [Tags]    api
    ${products}=    Get Catalog Products    hammer
    Length Should Be    ${products}    1
    Should Be Equal    ${products}[0][name]    Hammer

Unknown Product Returns Not Found
    [Tags]    api    negative
    ${response}=    GET On Session    catalog    /api/products/999    expected_status=404
    Should Be Equal    ${response.json()}[error]    not found

Unknown Search Returns Empty List
    [Tags]    api    negative
    ${products}=    Get Catalog Products    nonexistent
    Should Be Empty    ${products}
