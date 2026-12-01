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
    return {"stress_mpa": round(stress, 4), "factor_of_safety": round(fos, 4),
            "decision": "SAFE" if fos >= MIN_FACTOR_OF_SAFETY else "REVIEW",
            "minimum_factor_of_safety": MIN_FACTOR_OF_SAFETY}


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
    result = analyze_stress(read_positive("Axial force (N): "),
                            read_positive("Area (mm^2): "),
                            read_positive("Allowable stress (MPa): "))
    print(f"Calculated stress: {result['stress_mpa']:.4f} MPa")
    print(f"Factor of safety: {result['factor_of_safety']:.4f}")
    print(f"Decision: {result['decision']} (illustrative threshold 1.5)")


if __name__ == "__main__":
    main()
