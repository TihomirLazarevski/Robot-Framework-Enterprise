*** Settings ***
Resource    ../../resources/keywords/catalog.resource
Test Teardown    Close Browser    ALL

*** Test Cases ***
Mobile Catalog Has No Horizontal Overflow
    [Tags]    ui    mobile
    New Browser    ${BROWSER}    headless=${HEADLESS}    channel=${BROWSER_CHANNEL}
    ${viewport}=    Create Dictionary    width=${375}    height=${812}
    New Context    viewport=${viewport}
    New Page    ${BASE_URL}
    ${fits}=    Evaluate JavaScript    ${None}    () => document.documentElement.scrollWidth <= innerWidth
    Should Be True    ${fits}

Search Input Has Associated Label
    [Tags]    ui    accessibility
    Open Catalog
    ${label}=    Evaluate JavaScript    ${SEARCH}    element => Array.from(element.labels).some(label => label.textContent.trim().length > 0)
    Should Be True    ${label}

