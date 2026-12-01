# Test Plan and Test Report

Run from repository root:
```bash
python -m unittest discover -s tests -v
```

The suite defines 17 tests (11 calculation tests and 6 API integration tests): known calculation, exact threshold, above threshold, below threshold, zero force, negative area, zero allowable stress, string, boolean, NaN, and infinity.

The test imports from the python directory using a path relative to the test file, so the root command does not require manual PYTHONPATH configuration.

## API manual test matrix

| Request | Expected HTTP status |
|---|---:|
| Valid JSON with all fields | 200 |
| Malformed JSON | 400 |
| JSON array instead of object | 400 |
| Missing or extra field | 400 |
| Zero/negative/non-numeric/non-finite value | 400 |
| Unknown endpoint | 404 |
| Empty/oversized body | 400 |

## Execution evidence
This is the test plan and expected-result specification. GitHub Actions is configured to execute the suite on pushes and pull requests. Do not label tests passed until the workflow reports success. Record date, Python version, exact command, number run, and pass/fail summary after execution.

Compile C:
```bash
gcc -std=c11 -Wall -Wextra -Wpedantic c/stress_analyzer.c -o stress_analyzer
```
Compile Java:
```bash
javac java/StressAnalyzer.java
```
Use the same sample inputs and compare stress, factor of safety, and decision across all languages.
