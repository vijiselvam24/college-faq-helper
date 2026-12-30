# Day 21 - Test Report

Date: 30-12-2026
Project: College FAQ Helper

## Automatic Test Results

Total tests: 19
Passed: 19
Failed: 0

Command used:
python -m pytest -v

## Test Cases

| Test ID | Test Description | Expected Result | Actual Result |
|---------|------------------|-----------------|---------------|
| R1 | Submit an empty question | Show validation error | PASS |
| R2 | Ask library timings | Return library information | PASS |
| R3 | Ask an unrelated cricket question | Show unknown answer | PASS |
| R4 | AI unavailable | Show FAQ fallback answer | PASS |

## Findings

1. All 19 automatic tests passed.
2. When the AI service is unavailable, the application can display the FAQ answer instead.
3. Unrelated questions receive a safe unknown response.

## Conclusion

The College FAQ Helper passed all 19 automatic tests.
The main application features are working as expected.