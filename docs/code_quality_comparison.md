# Code Quality Analysis — Manual vs AI-Assisted

## Method
Compare a manually written solution and an AI-assisted solution using the same problem, requirements, test inputs, compiler/runtime, and reviewer. This repository contains the AI-assisted reference solution and common test plan. A separately identifiable manual implementation and actual observations are needed before drawing an empirical conclusion.

## Rubric
Score each category from 1 (poor) to 5 (excellent).

| Category | Review criteria |
|---|---|
| Correctness | Formula, units, threshold, output |
| Validation | Zero, negative, string, NaN, infinity |
| Readability | Naming, structure, comments |
| Maintainability | Reuse, modularity, consistency |
| Testing | Test quality and actual pass/fail evidence |
| Documentation | Setup, assumptions, API, limitations |

## Evidence table — complete after experiment
| Metric | Manual | AI-assisted | Evidence |
|---|---|---|---|
| Time to first working version | To measure | To measure | Start/end timestamps |
| Tests executed/passed | To record | To record | Test output |
| Defects found | To record | To record | Defect log |
| Correctness score (1–5) | To score | To score | Reviewer notes |
| Validation score (1–5) | To score | To score | Edge-case output |
| Readability score (1–5) | To score | To score | Code review |
| Maintainability score (1–5) | To score | To score | Code review |
| Testing score (1–5) | To score | To score | Test output |
| Documentation score (1–5) | To score | To score | Documentation review |

## Discussion
**Possible AI strengths:** quick first drafts, test suggestions, explanations, and translation between languages.  
**Possible AI risks:** plausible but incorrect code, missed edge cases, inconsistent units, and dependency on prompt quality. Generated code needs human review and execution.  
**Possible manual strengths:** learner ownership and understanding.  
**Possible manual risks:** missed edge cases, duplicated logic, and slower debugging for beginners.

## Conclusion
Neither approach is automatically superior. A fair conclusion depends on completed measurements and review evidence. Do not fabricate timings, tool ratings, or test results. AI should support—not replace—programming fundamentals and verification.
