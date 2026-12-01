# Debugging and Optimisation

| Potential defect | Risk | Corrective practice |
|---|---|---|
| Zero area | Division by zero | Validate positive area before division |
| Zero/negative input | Invalid model input | Require all inputs > 0 |
| NaN/infinity | Contaminates calculations | Use isfinite / Double.isFinite |
| Python bool accepted as int | Wrong type accepted | Explicitly reject bool |
| Threshold differs by language | Inconsistent output | Use 1.5 everywhere |
| Unit mismatch | Incorrect interpretation | State N, mm², MPa consistently |
| Unchecked scanf / Java input | Bad input crashes | Check conversion and handle exceptions |
| Malformed JSON | API crash | Return JSON HTTP 400 |
| Duplicate API formula | Behaviour drifts | Reuse analyze_stress |

These are common review targets, not claims that every draft contained each defect.

## Optimisation decisions
1. Calculation is separate from terminal input.
2. Validation occurs before division.
3. API reuses the same Python function.
4. C returns success/failure and uses output parameters.
5. Java groups results in a small result class.
6. Standard libraries avoid third-party setup.

No benchmark is claimed. The calculation has a fixed number of scalar inputs, so performance complexity is constant. Improvements target clarity, reliability, and reuse.

## Reviewer checklist
- Same formula, units, and threshold in all languages.
- Finite positive values only.
- Console input errors handled.
- API errors returned as JSON.
- No unsupported real-world safety claim.
