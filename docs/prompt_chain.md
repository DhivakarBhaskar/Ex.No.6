# Prompt Chain — AI-Assisted Programming and Debugging

## Scenario
Build an educational Beam Stress and Safety-Factor Analyzer in Python, C, and Java with identical formulae, units, validation rules, and illustrative threshold.

## Prompt 1 — Understand the problem
"Act as an engineering-computing tutor. Explain axial stress and factor of safety using force (N), area (mm²), and allowable stress (MPa). State formulae, assumptions, units, valid inputs, outputs, and limitations. Do not code yet."
Expected: stress = force / area; 1 N/mm² = 1 MPa; factor of safety = allowable / calculated stress.

## Prompt 2 — Requirements
"Create functional and non-functional requirements. Include finite positive inputs, invalid inputs, edge cases, output fields, identical Python/C/Java behaviour, and SAFE when factor of safety >= 1.5. Treat 1.5 as an illustrative project rule."

## Prompt 3 — Architecture and API
"Design three command-line implementations with calculation separate from I/O. Add a Python standard-library REST API: POST /analyze, JSON request with exactly force_n, area_mm2, allowable_stress_mpa. Define success and error responses."

## Prompt 4 — Python
"Generate Python 3 function analyze_stress(force_n, area_mm2, allowable_stress_mpa). Reject booleans, strings, NaN, infinity, zero, and negative values. Return rounded stress, factor of safety, decision, and threshold. Keep terminal input separate."

## Prompt 5 — C
"Generate portable C11 code using double, isfinite, explicit validation, output parameters, and an error return. Check scanf results. Keep formula and threshold identical."

## Prompt 6 — Java
"Generate Java code using Double.isFinite, positive-input validation, a result class, and handled non-numeric console input. Match Python and C behaviour."

## Prompt 7 — API integration
"Create a Python HTTP server with POST /analyze. Validate JSON type, exact fields, body size, and values. Return HTTP 200 for valid input, 400 for malformed/invalid input, and 404 for unknown routes. Reuse the core function."

## Prompt 8 — Debugging
"Review source for division by zero, non-finite values, boolean-as-number bugs, inconsistent thresholds, unit mistakes, unchecked input, malformed JSON, and duplicated calculation logic. For each real finding, show reproduction, impact, severity, and fix. Do not invent findings."

## Prompt 9 — Optimisation and complexity
"Improve readability, modularity, and reuse without changing outputs. Avoid unnecessary dependencies. Explain time and auxiliary-space complexity. Do not claim speed improvements without benchmarks."

## Prompt 10 — Unit tests
"Generate unittest cases for normal calculations, exact/above/below threshold, zero/negative, string, boolean, NaN, infinity. Include API cases for valid JSON, malformed JSON, wrong shape, missing/extra fields, invalid values, and unknown path. Give exact run command."

## Prompt 11 — Quality comparison
"Compare manual and AI-assisted implementations using the same test plan and rubric: correctness, validation, readability, maintainability, testing, documentation. Separate measured evidence from reviewer judgement; do not invent timings or scores."

## Workflow
Problem → Requirements → Architecture/API → Python/C/Java generation → Review/debug → Optimisation/complexity → Tests → Comparison → Documentation.

## Responsible use
AI output is a draft, not proof of correctness. Compile, run, test, and understand the code. This simplified calculation must not be used as real engineering approval.
