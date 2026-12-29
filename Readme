
# Task 03 – Test Sensor Logic

## Project Overview
This project focuses on testing the sensor logic of a simulated sensor monitoring system as part of the SWYNEX Embedded Systems Internship.

The Python program processes supplied sensor records, validates inputs and applies threshold-based decision logic.

## Tools Used
- Python 3
- CSV module
- Microsoft Excel
- GitHub

## Input Files
- practice-data.csv
- mock-input (1).json
- data-dictionary (1).csv
- validation-template (1).csv

## Sensor Logic
- NORMAL: Value is less than or equal to the threshold.
- ALERT: Value is greater than the threshold.
- INVALID: Required input is missing, non-numeric or uses an unsupported sensor type.

## Test Execution Results

Total records processed: 24

| State | Records |
|---|---:|
| NORMAL | 11 |
| ALERT | 13 |
| INVALID | 0 |

## Validation Results

Six test cases were executed:

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Missing value | PASS |
| T03 | Unsupported sensor | PASS |
| T04 | Value equals threshold | PASS |
| T05 | Value exceeds threshold | PASS |
| T06 | Non-numeric value | PASS |

**Passed:** 6  
**Failed:** 0

## Output Files
- sensor_logic_test_results.csv
- validation_results.csv

## Assumptions and Limitations
- The supplied practice-data.csv is the primary input.
- Supported sensor types are voltage, current and temperature.
- A value equal to the threshold is considered NORMAL.
- A value above the threshold is considered ALERT.
- Testing uses supplied practice data and additional synthetic validation cases.
- No physical hardware testing was performed.
- Measurement units were not specified in the supplied data dictionary.

## Conclusion
The sensor logic testing program processed all 24 supplied records and passed all six validation test cases.
