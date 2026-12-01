# Ex.No.6 — AI-Assisted Programming and Debugging

**Mini-project:** Beam Stress and Safety-Factor Analyzer  
**Languages:** Python, C, Java

## Aim
Use effective prompts to generate, inspect, debug, optimise, test, and compare equivalent programs in Python, C, and Java. Demonstrate a JSON REST API in Python.

## Problem
Calculate axial stress and factor of safety from force (N), cross-sectional area (mm²), and allowable stress (MPa).

Stress (MPa) = Force (N) / Area (mm²), because 1 N/mm² = 1 MPa.  
Factor of safety = Allowable stress / Calculated stress.

This demo labels a result SAFE when factor of safety is at least 1.5; otherwise it labels it REVIEW. The 1.5 value is an illustrative project rule, not a design-code recommendation.

**Important:** This is a simplified educational calculator, not a structural design or approval tool. It omits buckling, bending, fatigue, stress concentrations, load combinations, material variability, and applicable design codes. Never use it to approve real components.

## Objectives
1. Generate equivalent Python, C, and Java programs.
2. Use prompts for requirements, architecture, coding, debugging, optimisation, complexity, and tests.
3. Identify and correct common defects.
4. Explain time and space complexity.
5. Add a Python JSON API and test its request handling.
6. Compare manual and AI-assisted coding with the same rubric and test plan.

## Repository structure
- python/stress_analyzer.py — Python calculation and CLI
- python/api_server.py — Python JSON REST API
- c/stress_analyzer.c — C implementation
- java/StressAnalyzer.java — Java implementation
- tests/test_stress_analyzer.py — Python unit tests
- docs/prompt_chain.md — prompts and workflow
- docs/debugging_and_optimisation.md — defect review and improvements
- docs/api_guide.md — API contract and examples
- docs/test_report.md — test plan and execution-record template
- docs/code_quality_comparison.md — manual vs AI-assisted analysis

## Run the programs

Python: `python python/stress_analyzer.py`

C:
```bash
gcc -std=c11 -Wall -Wextra -Wpedantic c/stress_analyzer.c -o stress_analyzer
./stress_analyzer
```

Java:
```bash
javac java/StressAnalyzer.java
java -cp java StressAnalyzer
```

## Sample
Input: force = 30000 N, area = 200 mm², allowable stress = 150 MPa.  
Calculated stress = 150 MPa; factor of safety = 1.00; decision = REVIEW.

## Python REST API
Start: `python python/api_server.py`

```bash
curl -X POST http://127.0.0.1:8000/analyze -H "Content-Type: application/json" -d '{"force_n":30000,"area_mm2":200,"allowable_stress_mpa":150}'
```

The API accepts exactly three fields: `force_n`, `area_mm2`, and `allowable_stress_mpa`. See [API guide](docs/api_guide.md).

## Unit tests
From the repository root:
```bash
python -m unittest discover -s tests -v
```
The suite contains 17 checks: 11 calculation tests and 6 API integration tests. It covers threshold behaviour, invalid values, malformed JSON, wrong request shape, and unknown routes. GitHub Actions also compiles the C and Java programs. See [test report](docs/test_report.md). Do not report tests as passed unless the command has actually been run.

## Prompt chain and quality analysis
See [prompt chain](docs/prompt_chain.md), [debugging and optimisation](docs/debugging_and_optimisation.md), and [code quality comparison](docs/code_quality_comparison.md).

## Complexity
The calculation uses a fixed number of arithmetic operations and validations: time O(1), auxiliary space O(1). The API calculation is also constant-time for this fixed-size request.

## Result
The repository provides equivalent Python, C, and Java implementations, a Python JSON API, Python unit tests, prompt-chain documentation, debugging and optimisation analysis, complexity explanation, and a transparent code-quality comparison framework. A GitHub Actions workflow is included to run the Python suite and compile C/Java on pushes and pull requests. No measured AI-product comparison or test pass claim is fabricated.