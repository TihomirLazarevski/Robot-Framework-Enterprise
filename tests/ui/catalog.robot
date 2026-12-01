*** Settings ***
Resource         ../../resources/keywords/catalog.resource
Test Setup       Open Catalog
Test Teardown    Close Browser    ALL

*** Test Cases ***
Catalog Lists All Products
    [Tags]    smoke    ui
    Catalog Should Contain Count    3

Search Filters Catalog
    [Tags]    ui    regression
    [Template]    Search And Verify
    Hammer    1
    SAW       1
    missing   0
    ${EMPTY}  3

Cart Counts Repeated Additions
    [Tags]    ui    regression
    Add First Product
    Cart Should Contain Count    1
    Add First Product
    Cart Should Contain Count    2

*** Keywords ***
Search And Verify
    [Arguments]    ${query}    ${count}
    Search Catalog    ${query}
    Catalog Should Contain Count    ${count}
