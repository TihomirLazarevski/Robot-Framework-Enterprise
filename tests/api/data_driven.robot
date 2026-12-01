*** Settings ***
Resource    ../../resources/keywords/api.resource
Library    ../../libraries/TestData.py
Suite Setup    Create Catalog Session
Suite Teardown    Delete All Sessions

*** Test Cases ***
JSON Search Dataset
    [Tags]    api    data-driven
    ${rows}=    Load Json    ${CURDIR}/../../testdata/search.json
    FOR    ${row}    IN    @{rows}
        ${products}=    Get Catalog Products    ${row}[query]
        Length Should Be    ${products}    ${row}[count]
    END

CSV Search Dataset
    [Tags]    api    data-driven
    ${rows}=    Load Csv    ${CURDIR}/../../testdata/search.csv
    FOR    ${row}    IN    @{rows}
        ${products}=    Get Catalog Products    ${row}[query]
        Length Should Be    ${products}    ${row}[count]
    END

Catalog Response Time Budget
    [Tags]    api    performance
    ${response}=    GET On Session    catalog    /api/products    expected_status=200
    Should Be True    $response.elapsed.total_seconds() < 2
