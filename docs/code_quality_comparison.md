# Code Quality Analysis — Manual vs AI-Assisted Programming

## Comparison method

This is a **qualitative code-review comparison**, not a timed experiment. The AI-assisted column refers to the actual repository implementation. The manual column describes a typical learner-written first version of this same small exercise; it is not falsely presented as code written or timed by the student.

Both approaches should be judged against the same requirements: correct formula, N/mm²-to-MPa unit interpretation, finite positive inputs, the illustrative 1.5 threshold, readable code, and repeatable tests.

## Comparative review

| Quality criterion | Typical manual first draft | AI-assisted repository implementation | Review finding |
|---|---|---|---|
| Correctness | Can implement the formula correctly, but unit and threshold mistakes are possible | Formula and threshold are explicit and aligned across the three languages | AI draft is easier to cross-check because the contract is documented |
| Input validation | A beginner may check only whether values are numeric | Python rejects booleans, non-numeric, non-finite, zero, and negative inputs; C and Java validate finite positive numbers | AI-assisted version documents and handles more edge cases |
| Readability | Often short and familiar, but may mix input and calculation | Calculation is separated from console interaction; names describe units | AI-assisted version has clearer separation |
| Maintainability | Repeated formula in CLI/API can drift | API reuses the Python calculation function; language versions follow one contract | AI-assisted structure is easier to update consistently |
| Testing | Manual trial-and-error may cover only a sample input | Automated calculation tests and API integration tests are included | Automated tests provide repeatable checks |
| API integration | Usually absent from a first command-line draft | Python standard-library HTTP endpoint with JSON validation and error responses | AI-assisted version covers the API part of the exercise |
| Documentation | May contain only aim and result | Includes prompts, architecture/workflow, API guide, test plan, limitations, and complexity | AI-assisted version is more complete as a submission artifact |

## Code quality rubric

Scores below are **reviewer assessments of the repository implementation only**, not measured scores for a student's manual implementation.

| Category | Repository assessment | Reason |
|---|---:|---|
| Correctness and consistency | 4/5 | Shared formula, units, and threshold; cross-language runtime verification remains a CI task |
| Input validation | 4/5 | Strong scalar validation; CLI and API edge cases can be expanded further |
| Readability | 4/5 | Descriptive names and separation of calculation from I/O |
| Maintainability | 4/5 | Reused Python calculation and standard-library-only implementation |
| Testing design | 4/5 | Calculation and API integration cases are present; actual GitHub Actions outcome should be checked |
| Documentation | 5/5 | Prompts, API, debugging, limitations, complexity, and comparison are documented |

## Strengths and risks

**Manual coding**
- Strength: encourages the learner to understand syntax, control flow, and implementation decisions.
- Risk: a beginner may overlook boundary cases, duplicate logic, or delay testing until late.

**AI-assisted coding**
- Strength: helps create a first draft, translate a shared algorithm into several languages, suggest edge cases, and structure tests.
- Risk: generated code can be plausible but wrong; it still needs compilation, execution, review, and explanation by the learner.

## Conclusion

For this repository, AI assistance helped produce a broader, more documented implementation with validation and repeatable tests. That does not prove AI is always faster or better than manual coding. The fairest conclusion is that AI is useful as a programming assistant when the learner supplies clear requirements and verifies the result. No unobserved time savings, AI product rankings, or manual test scores are claimed.
