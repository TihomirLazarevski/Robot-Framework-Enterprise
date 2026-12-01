*** Settings ***
Library      RequestsLibrary
Variables    ../../config/environment.py

*** Keywords ***
Create Catalog Session
    Create Session    catalog    ${BASE_URL}

Get Catalog Products
    [Arguments]    ${query}=${EMPTY}
    ${params}=    Create Dictionary    q=${query}
    ${response}=    GET On Session    catalog    /api/products    params=${params}    expected_status=200
    RETURN    ${response.json()}
