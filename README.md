# Ex.No.6 — AI-Assisted Programming and Debugging

**Mini-project:** Beam Stress and Safety-Factor Analyzer  
**Languages:** Python 3, C11, Java  
**Integration:** Python JSON REST API  
**Assignment focus:** Prompt engineering, code generation, debugging, optimisation, complexity analysis, unit testing, and manual-versus-AI-assisted code quality.

---

## 1. Aim

To learn how to design effective prompts for AI tools and use them responsibly during programming tasks. The same engineering-computing problem is implemented in Python, C, and Java. The solutions are reviewed, debugged, optimised, tested, and compared.

## 2. Problem statement

Create a small educational program that calculates axial stress and factor of safety from:

- Axial force in newtons (N)
- Cross-sectional area in square millimetres (mm²)
- Allowable stress in megapascals (MPa)

### Formulae

$$
\text{Axial stress (MPa)} = \frac{\text{Force (N)}}{\text{Area (mm}^2\text{)}}
$$

Since 1 N/mm² = 1 MPa, no additional unit conversion is needed.

$$
\text{Factor of safety} = \frac{\text{Allowable stress}}{\text{Calculated stress}}
$$

For this classroom exercise, the program displays **SAFE** when the factor of safety is at least **1.5**, otherwise it displays **REVIEW**. The value 1.5 is an illustrative project threshold only; it is not a design-code recommendation.

### Example

- Force = 30,000 N
- Area = 200 mm²
- Allowable stress = 150 MPa
- Calculated stress = 30,000 / 200 = 150 MPa
- Factor of safety = 150 / 150 = 1.00
- Result = REVIEW

## 3. Scope and safety limitation

This is a simplified educational calculator, not a structural design, certification, or approval tool. It considers only a basic axial-stress calculation. It does not analyse buckling, bending, fatigue, stress concentrations, load combinations, material variability, connections, or applicable engineering codes. Never use this program to approve or construct a real component. A qualified engineer and the applicable standards are required for real engineering decisions.

## 4. Objectives and assignment coverage

1. Generate equivalent programs in Python, C, and Java using AI-assisted prompts.
2. Design prompts for problem understanding, requirements, architecture, code generation, debugging, optimisation, complexity, and testing.
3. Identify common programming defects and explain their impact and correction.
4. Improve readability, validation, modularity, and reuse without changing the required calculation.
5. Explain time and auxiliary-space complexity.
6. Generate unit tests and API integration tests.
7. Integrate the Python calculation with a JSON REST API.
8. Compare manual coding and AI-assisted coding using a common quality rubric.
9. Explain why AI-generated code must be reviewed, compiled, and tested by the learner.

## 5. System design and workflow

```mermaid
flowchart TD
    A[User inputs force, area, allowable stress] --> B[Validate all inputs]
    B -->|Invalid| C[Display validation error]
    B -->|Valid| D[Calculate axial stress]
    D --> E[Calculate factor of safety]
    E --> F{Factor of safety >= 1.5?}
    F -->|Yes| G[Display SAFE]
    F -->|No| H[Display REVIEW]
```

### Program architecture

- **Input layer:** reads three numeric values from the command line or receives JSON through the API.
- **Validation layer:** rejects invalid, non-finite, zero, and negative values.
- **Calculation layer:** calculates stress and factor of safety.
- **Decision layer:** applies the illustrative 1.5 threshold.
- **Output layer:** displays the result or returns a JSON response.

### Data flow

```text
Input -> Validation -> Stress calculation -> Factor-of-safety calculation
      -> Threshold check -> Result
```

## 6. Prompt engineering and prompt chain

The following prompts form a staged prompt chain. Each stage uses the previous stage's requirements and output as context. They are reusable prompts for ChatGPT, Gemini, Claude, or another coding assistant. The expected outputs below describe what a satisfactory response should contain; they are not claimed to be verbatim responses collected from every AI platform.

### Prompt 1 — Understand the problem

**Prompt**

> Act as an engineering-computing tutor. Explain axial stress and factor of safety using force (N), area (mm²), and allowable stress (MPa). State the formulae, units, assumptions, valid inputs, outputs, and limitations. Do not write code yet.

**Expected result:** Define stress as force divided by area, factor of safety as allowable stress divided by calculated stress, and explain that N/mm² is equivalent to MPa.

### Prompt 2 — Requirement analysis

**Prompt**

> Convert the problem into functional and non-functional requirements. Include valid and invalid inputs, finite-number checks, edge cases, output fields, identical Python/C/Java behaviour, and the illustrative rule SAFE when factor of safety is greater than or equal to 1.5. Do not treat 1.5 as an engineering standard.

**Expected result**

- Accept three finite positive numeric values.
- Reject strings, non-finite values, zero, and negative values.
- Calculate stress and factor of safety.
- Display a consistent decision in all three languages.
- Keep calculation logic separate from input/output where practical.

### Prompt 3 — Architecture and API

**Prompt**

> Design three command-line implementations with calculation logic separated from input/output. Also design a Python standard-library REST API using POST /analyze. The JSON request must contain exactly force_n, area_mm2, and allowable_stress_mpa. Define success and error responses.

**Expected result:** A layered design with shared formulae and a JSON endpoint that validates request shape and values.

### Prompt 4 — Generate Python

**Prompt**

> Generate Python 3 code with a reusable analyze_stress(force_n, area_mm2, allowable_stress_mpa) function. Reject booleans, strings, NaN, infinity, zero, and negative values. Return rounded stress, factor of safety, decision, and threshold. Keep terminal input separate from the calculation.

### Prompt 5 — Generate C

**Prompt**

> Generate portable C11 code using double, isfinite, explicit positive-input validation, output parameters, and a success/failure return value. Check every scanf result. Keep the formula and threshold identical to the Python specification.

### Prompt 6 — Generate Java

**Prompt**

> Generate Java code using Double.isFinite, positive-input validation, a small result class, and handled non-numeric console input. Match the Python and C formulae, units, threshold, and output.

### Prompt 7 — API integration

**Prompt**

> Create a Python HTTP server with POST /analyze. Validate the JSON object, exact required fields, request-body size, and numeric values. Return HTTP 200 for valid input, HTTP 400 for malformed or invalid requests, and HTTP 404 for unknown routes. Reuse analyze_stress rather than duplicating the formula.

### Prompt 8 — Debugging

**Prompt**

> Review the Python, C, Java, and API source for division by zero, non-finite values, Python boolean-as-number behaviour, inconsistent thresholds, unit mistakes, unchecked console input, malformed JSON, and duplicated calculation logic. For every real finding, show reproduction, impact, severity, and correction. Do not invent bugs that are not present.

### Prompt 9 — Optimisation

**Prompt**

> Improve readability, modularity, validation, and reuse without changing outputs. Avoid unnecessary dependencies. Explain time and auxiliary-space complexity. Do not claim speed improvements unless supported by benchmarks.

### Prompt 10 — Unit tests

**Prompt**

> Generate Python unittest cases for normal calculations, exact/above/below threshold, zero and negative inputs, strings, booleans, NaN, and infinity. Add API integration tests for valid JSON, malformed JSON, wrong request shape, missing/extra fields, invalid values, and unknown routes. Provide the exact test command.

### Prompt 11 — Code quality comparison

**Prompt**

> Compare a manual first-draft approach and an AI-assisted implementation using the same requirements and test plan. Assess correctness, validation, readability, maintainability, testing, API integration, and documentation. Clearly separate observed evidence from reviewer judgement. Do not invent timings, benchmark results, or manual test scores.

### Prompt chaining sequence

```text
Problem understanding
  -> Requirements
  -> Architecture and API
  -> Python / C / Java generation
  -> Debugging and review
  -> Optimisation and complexity
  -> Unit and integration tests
  -> Code quality comparison
  -> Final documentation
```

## 7. Python implementation

**File:** `python/stress_analyzer.py`

```python
"""Educational axial stress and factor-of-safety calculator."""
from math import isfinite

MIN_FACTOR_OF_SAFETY = 1.5


def analyze_stress(force_n, area_mm2, allowable_stress_mpa):
    """Return stress, factor of safety and illustrative decision."""
    values = (force_n, area_mm2, allowable_stress_mpa)
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in values):
        raise TypeError("All inputs must be numeric values.")
    if not all(isfinite(v) for v in values):
        raise ValueError("All inputs must be finite numbers.")
    if force_n <= 0 or area_mm2 <= 0 or allowable_stress_mpa <= 0:
        raise ValueError("All inputs must be greater than zero.")

    stress = force_n / area_mm2
    fos = allowable_stress_mpa / stress
    return {
        "stress_mpa": round(stress, 4),
        "factor_of_safety": round(fos, 4),
        "decision": "SAFE" if fos >= MIN_FACTOR_OF_SAFETY else "REVIEW",
        "minimum_factor_of_safety": MIN_FACTOR_OF_SAFETY,
    }


def read_positive(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if isfinite(value) and value > 0:
                return value
        except ValueError:
            pass
        print("Enter a finite number greater than zero.")


def main():
    print("BEAM STRESS ANALYZER (EDUCATIONAL)")
    result = analyze_stress(
        read_positive("Axial force (N): "),
        read_positive("Area (mm^2): "),
        read_positive("Allowable stress (MPa): "),
    )
    print(f"Calculated stress: {result['stress_mpa']:.4f} MPa")
    print(f"Factor of safety: {result['factor_of_safety']:.4f}")
    print(f"Decision: {result['decision']} (illustrative threshold 1.5)")


if __name__ == "__main__":
    main()
```

**Run:** `python python/stress_analyzer.py`

## 8. C implementation

**File:** `c/stress_analyzer.c`

```c
/* Educational axial stress and factor-of-safety calculator. */
#include <math.h>
#include <stdio.h>

#define MIN_FACTOR_OF_SAFETY 1.5

int analyze_stress(double force_n, double area_mm2, double allowable_mpa,
                   double *stress_mpa, double *fos) {
    if (stress_mpa == NULL || fos == NULL) return 0;
    if (!isfinite(force_n) || !isfinite(area_mm2) || !isfinite(allowable_mpa)) return 0;
    if (force_n <= 0.0 || area_mm2 <= 0.0 || allowable_mpa <= 0.0) return 0;

    *stress_mpa = force_n / area_mm2;
    *fos = allowable_mpa / *stress_mpa;
    return 1;
}

int main(void) {
    double force, area, allowable, stress, fos;

    printf("BEAM STRESS ANALYZER (EDUCATIONAL)\n");
    printf("Axial force (N): ");
    if (scanf("%lf", &force) != 1) {
        fprintf(stderr, "Invalid force.\n");
        return 1;
    }
    printf("Area (mm^2): ");
    if (scanf("%lf", &area) != 1) {
        fprintf(stderr, "Invalid area.\n");
        return 1;
    }
    printf("Allowable stress (MPa): ");
    if (scanf("%lf", &allowable) != 1) {
        fprintf(stderr, "Invalid allowable stress.\n");
        return 1;
    }

    if (!analyze_stress(force, area, allowable, &stress, &fos)) {
        fprintf(stderr, "Inputs must be finite and greater than zero.\n");
        return 1;
    }

    printf("Calculated stress: %.4f MPa\n", stress);
    printf("Factor of safety: %.4f\n", fos);
    printf("Decision: %s (illustrative threshold 1.5)\n",
           fos >= MIN_FACTOR_OF_SAFETY ? "SAFE" : "REVIEW");
    return 0;
}
```

**Compile and run (GCC):**

```bash
gcc -std=c11 -Wall -Wextra -Wpedantic c/stress_analyzer.c -o stress_analyzer
./stress_analyzer
```

## 9. Java implementation

**File:** `java/StressAnalyzer.java`

```java
import java.util.InputMismatchException;
import java.util.Scanner;

/** Educational axial stress and factor-of-safety calculator. */
public class StressAnalyzer {
    private static final double MIN_FACTOR_OF_SAFETY = 1.5;

    private static final class Result {
        final double stressMpa;
        final double factorOfSafety;

        Result(double stressMpa, double factorOfSafety) {
            this.stressMpa = stressMpa;
            this.factorOfSafety = factorOfSafety;
        }
    }

    private static Result analyze(double forceN, double areaMm2, double allowableMpa) {
        if (!Double.isFinite(forceN) || !Double.isFinite(areaMm2)
                || !Double.isFinite(allowableMpa)) {
            throw new IllegalArgumentException("Inputs must be finite.");
        }
        if (forceN <= 0 || areaMm2 <= 0 || allowableMpa <= 0) {
            throw new IllegalArgumentException("Inputs must be greater than zero.");
        }

        double stress = forceN / areaMm2;
        return new Result(stress, allowableMpa / stress);
    }

    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.println("BEAM STRESS ANALYZER (EDUCATIONAL)");
            System.out.print("Axial force (N): ");
            double force = scanner.nextDouble();
            System.out.print("Area (mm^2): ");
            double area = scanner.nextDouble();
            System.out.print("Allowable stress (MPa): ");
            double allowable = scanner.nextDouble();

            Result result = analyze(force, area, allowable);
            System.out.printf("Calculated stress: %.4f MPa%n", result.stressMpa);
            System.out.printf("Factor of safety: %.4f%n", result.factorOfSafety);
            System.out.println("Decision: "
                    + (result.factorOfSafety >= MIN_FACTOR_OF_SAFETY ? "SAFE" : "REVIEW")
                    + " (illustrative threshold 1.5)");
        } catch (InputMismatchException ex) {
            System.err.println("Invalid input: enter numeric values.");
            System.exit(1);
        } catch (IllegalArgumentException ex) {
            System.err.println("Invalid input: " + ex.getMessage());
            System.exit(1);
        }
    }
}
```

**Compile and run:**

```bash
javac java/StressAnalyzer.java
java -cp java StressAnalyzer
```

## 10. Python REST API integration

**File:** `python/api_server.py`

The standard-library HTTP server exposes `POST /analyze` on `127.0.0.1:8000`. It accepts a JSON object containing exactly three keys: `force_n`, `area_mm2`, and `allowable_stress_mpa`.

```python
"""Local JSON REST API for the educational stress calculator."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from stress_analyzer import analyze_stress


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/analyze":
            self.send_json(404, {"error": "Use POST /analyze."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 16384:
                self.send_json(400, {"error": "Body must be 1 to 16384 bytes."})
                return
            data = json.loads(self.rfile.read(length))
            required = {"force_n", "area_mm2", "allowable_stress_mpa"}
            if not isinstance(data, dict) or set(data) != required:
                self.send_json(400, {
                    "error": "JSON object must contain exactly force_n, area_mm2, allowable_stress_mpa."
                })
                return
            result = analyze_stress(
                data["force_n"], data["area_mm2"], data["allowable_stress_mpa"]
            )
            self.send_json(200, result)
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Malformed JSON."})
        except (TypeError, ValueError) as exc:
            self.send_json(400, {"error": str(exc)})

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), Handler)
    print("Listening at http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
```

### Start and test the API

Start the server from the repository root:

```bash
python python/api_server.py
```

In a second terminal, send a request:

```bash
curl -i -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"force_n":30000,"area_mm2":200,"allowable_stress_mpa":150}'
```

Expected successful response:

```json
{
  "stress_mpa": 150.0,
  "factor_of_safety": 1.0,
  "decision": "REVIEW",
  "minimum_factor_of_safety": 1.5
}
```

| Condition | HTTP status |
|---|---:|
| Valid request | 200 |
| Malformed JSON | 400 |
| JSON array or non-object body | 400 |
| Missing or extra field | 400 |
| Invalid, non-finite, zero, or negative value | 400 |
| Empty or oversized body | 400 |
| Unknown POST route | 404 |

**API limitation:** This is a localhost classroom demonstration, not a production-ready public API. It has no authentication, TLS, rate limiting, or deployment hardening.

## 11. Debugging: bugs to look for and corrections

The following are common defects that an AI coding assistant or human reviewer should check. They are review targets, not a claim that every defect was present in the final source.

| Potential bug | Why it matters | Correct approach |
|---|---|---|
| Area is zero | Division by zero | Reject area less than or equal to zero before calculation |
| Negative input | Invalid physical input for this exercise | Require all inputs to be positive |
| NaN or infinity | Can corrupt calculations and comparisons | Use `isfinite` / `Double.isFinite` |
| Python boolean accepted as integer | In Python, bool is a subclass of int | Explicitly reject bool |
| Different thresholds across languages | Inconsistent decisions | Use the same illustrative threshold, 1.5 |
| Unit mismatch | Produces incorrect interpretation | State N, mm², and MPa consistently |
| Unchecked C input conversion | Invalid text may leave variables unusable | Check every `scanf` return value |
| Unhandled Java input mismatch | Program may terminate with an unclear error | Catch `InputMismatchException` |
| Malformed API JSON | Request may crash or produce an invalid response | Catch JSON errors and return HTTP 400 |
| Duplicate API calculation formula | CLI and API behaviour may drift | Reuse `analyze_stress` |

### Debugging examples

**Example A — zero area**

- Input: force = 100 N, area = 0 mm².
- Defect if unchecked: division by zero.
- Fix: validate that area is finite and greater than zero before dividing.
- Expected behaviour: reject the input with a clear error.

**Example B — NaN**

- Input: force = NaN.
- Defect if unchecked: comparisons involving NaN do not behave like ordinary numeric comparisons.
- Fix: use finite-number validation before calculations.
- Expected behaviour: reject the input.

**Example C — Python boolean**

- Input: force = True.
- Defect if checked only with `isinstance(value, int)`: Python treats booleans as integers.
- Fix: reject booleans explicitly before accepting integer or float values.
- Expected behaviour: raise a type error.

**Example D — inconsistent threshold**

- Defect: Python uses 1.5 while another language uses 1.0.
- Impact: identical input can produce different decisions.
- Fix: define and apply one shared requirement in every implementation.

## 12. Optimisation and code quality improvements

The improvements in this exercise focus on maintainability and correctness rather than unmeasured speed gains:

1. **Separate calculation from input/output:** makes the calculation easier to test and reuse.
2. **Validate before division:** prevents invalid values reaching the formula.
3. **Reuse the Python calculation in the API:** avoids maintaining two versions of the same formula.
4. **Use clear variable names with units:** reduces confusion between force, area, stress, and factor of safety.
5. **Use standard libraries:** avoids unnecessary external dependencies for a small exercise.
6. **Handle input errors:** produces understandable messages instead of silently continuing.
7. **Keep a shared specification:** helps maintain equivalent behaviour across Python, C, and Java.

No runtime speed improvement is claimed because no benchmark was conducted.

## 13. Time and space complexity

The program accepts a fixed number of scalar inputs and performs a fixed number of validation checks and arithmetic operations.

| Operation | Time complexity | Auxiliary space |
|---|---|---|
| Input validation | O(1) | O(1) |
| Stress calculation | O(1) | O(1) |
| Factor-of-safety calculation | O(1) | O(1) |
| Threshold decision | O(1) | O(1) |
| Overall calculation | **O(1)** | **O(1)** |

**Explanation:** The number of operations does not increase with input magnitude. The function stores only a fixed number of scalar values and a small result object/dictionary. Therefore, both time and auxiliary space are constant.

The HTTP server has request parsing overhead proportional to the request-body length, but the body is limited to 16,384 bytes. The core calculation itself remains O(1).

## 14. Unit tests and integration tests

**Test file:** `tests/test_stress_analyzer.py`

Run all tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

The suite defines 17 tests: 11 calculation tests and 6 API integration tests.

### Calculation test cases

| Test | Input / condition | Expected result |
|---|---|---|
| Known calculation | 30,000 N; 200 mm²; 150 MPa | 150 MPa, FOS 1.0, REVIEW |
| Exact threshold | FOS = 1.5 | SAFE |
| Above threshold | FOS > 1.5 | SAFE |
| Below threshold | FOS < 1.5 | REVIEW |
| Zero force | Force = 0 | Reject |
| Negative area | Area < 0 | Reject |
| Zero allowable stress | Allowable = 0 | Reject |
| String input | Numeric field is text | Type error |
| Boolean input | Force = True | Type error |
| NaN | Non-finite input | Reject |
| Infinity | Non-finite input | Reject |

### API integration test cases

| Test | Expected HTTP status |
|---|---:|
| Valid JSON request | 200 |
| Malformed JSON | 400 |
| Missing field | 400 |
| JSON array instead of object | 400 |
| Invalid numeric value | 400 |
| Unknown route | 404 |

### Additional manual API checks

Also test an extra JSON field, empty body, oversized body, negative value, and non-finite JSON-like input. The API rejects malformed or invalid requests with HTTP 400.

### Test execution evidence

The repository contains the test definitions and the exact command above. A test is considered passed only after the command has actually been run successfully or the GitHub Actions job reports success. Do not present expected results as observed results. Record the environment, date, command, and actual pass/fail count when execution evidence is available.

## 15. Manual coding versus AI-assisted coding

### Comparison method

This is a qualitative code-review comparison, not a timed experiment. The AI-assisted column refers to the implementation in this repository. The manual column describes a typical learner's first draft of this same exercise; it is not falsely represented as code personally written or timed by the student.

Both approaches are assessed against the same requirements: correct formula, consistent units, finite positive inputs, the illustrative threshold, readable code, maintainability, and repeatable tests.

### Comparative analysis

| Quality criterion | Typical manual first draft | AI-assisted repository implementation | Review finding |
|---|---|---|---|
| Correctness | Learner may implement the formula correctly but can overlook units or threshold details | Formula and threshold are explicit and consistent in the three language versions | Shared specification makes cross-checking easier |
| Input validation | Beginner may check only whether input is numeric | Python rejects booleans, non-numeric, non-finite, zero, and negative values; C and Java validate finite positive values | AI-assisted version has explicit edge-case handling |
| Readability | May mix calculation and console input | Calculation is separated from I/O and names include units | Separation improves clarity |
| Maintainability | Formula may be duplicated when adding an API | API reuses the Python calculation function | Reuse reduces drift |
| Testing | May rely on a few manual examples | Automated calculation and API test cases are included | Tests make checks repeatable |
| API integration | Often omitted from a first CLI draft | Standard-library JSON endpoint included | More of the assignment is demonstrated |
| Documentation | May include only aim and result | Prompts, workflow, code, debugging, complexity, API, and tests are documented | More complete learning record |

### Code quality rubric

Scores below are reviewer assessments of the repository implementation only. They are not measured scores for a manual implementation and do not prove that AI is universally better.

| Category | Reviewer assessment | Reason |
|---|---:|---|
| Correctness and consistency | 4/5 | Shared formula, units, and threshold; cross-language runtime verification should still be performed |
| Input validation | 4/5 | Strong scalar validation and input checks |
| Readability | 4/5 | Descriptive names and separation of calculation from I/O |
| Maintainability | 4/5 | Python calculation is reused by the API; language versions follow one contract |
| Testing design | 4/5 | Calculation and API test cases are defined; actual execution result must be checked |
| Documentation | 5/5 | Requirements, prompts, implementation, debugging, complexity, API, and comparison are included |

### Strengths and risks

**Manual coding — strengths**
- Helps learners understand syntax, control flow, and implementation decisions.
- Builds independent debugging and problem-solving skills.

**Manual coding — risks**
- Beginners may overlook boundary cases.
- Repeated code can become inconsistent.
- Testing may be delayed or limited to one sample.

**AI-assisted coding — strengths**
- Can quickly create a first draft.
- Can translate a shared algorithm into multiple languages.
- Can suggest edge cases, tests, and documentation structure.

**AI-assisted coding — risks**
- Generated code can look correct while containing defects.
- The learner may not understand the generated solution.
- Compilation, execution, tests, and human review are still necessary.

### Fair conclusion

For this repository, AI assistance helped create a broader, more documented implementation with validation, an API, and repeatable test definitions. This does not prove that AI is always faster or better than manual coding. A fair conclusion is that AI is useful as a programming assistant when the learner provides clear requirements and independently verifies the result. No unobserved time savings, AI-platform rankings, or manual test scores are claimed.

## 16. GitHub Actions automation

The repository includes a workflow at `.github/workflows/validate.yml`. It is configured to:

- Run the Python unit and API integration tests on pushes and pull requests.
- Compile the C program with GCC using C11 warnings.
- Compile the Java program using `javac`.

Open the repository's **Actions** tab and inspect the latest **Validate Ex.No.6** run. A green check mark is the evidence that the corresponding job completed successfully. The workflow configuration itself is not proof of a successful run.

## 17. Repository file structure

```text
Ex.No.6/
├── README.md
├── python/
│   ├── stress_analyzer.py
│   └── api_server.py
├── c/
│   └── stress_analyzer.c
├── java/
│   └── StressAnalyzer.java
├── tests/
│   └── test_stress_analyzer.py
├── docs/
│   ├── prompt_chain.md
│   ├── debugging_and_optimisation.md
│   ├── api_guide.md
│   ├── test_report.md
│   └── code_quality_comparison.md
└── .github/
    └── workflows/
        └── validate.yml
```

The README above contains the complete assignment explanation, prompts, source-code listings, API example, debugging review, optimisation decisions, complexity analysis, test plan, and code-quality comparison. The separate source files remain in the repository so that the programs can be compiled and executed; the supporting documentation files are retained as supplementary copies.

## 18. Result

The AI-assisted programming and debugging exercise is documented with a common engineering-computing problem implemented in Python, C, and Java. The README includes the prompt chain, source code, Python REST API, debugging and optimisation review, complexity analysis, unit and integration test plan, and a transparent manual-versus-AI-assisted code quality comparison.

**Learning outcome:** AI can support programming, debugging, testing, and documentation, but the developer remains responsible for understanding, verifying, and safely using the generated code.
