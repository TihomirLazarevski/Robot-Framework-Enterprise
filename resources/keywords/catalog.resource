*** Settings ***
Library     Browser
Variables   ../../config/environment.py
Resource    ../locators/catalog.resource

*** Keywords ***
Open Catalog
    New Browser    ${BROWSER}    headless=${HEADLESS}    channel=${BROWSER_CHANNEL}
    New Context
    New Page    ${BASE_URL}
    Get Text    css=h1    ==    QA Catalog

Search Catalog
    [Arguments]    ${query}
    Fill Text    ${SEARCH}    ${query}

Catalog Should Contain Count
    [Arguments]    ${count}
    Get Element Count    ${PRODUCTS}    ==    ${count}

Add First Product
    Click    ${ADD_FIRST}

Cart Should Contain Count
    [Arguments]    ${count}
    Get Text    ${CART}    ==    ${count}

