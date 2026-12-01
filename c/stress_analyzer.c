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
    if (scanf("%lf", &force) != 1) { fprintf(stderr, "Invalid force.\n"); return 1; }
    printf("Area (mm^2): ");
    if (scanf("%lf", &area) != 1) { fprintf(stderr, "Invalid area.\n"); return 1; }
    printf("Allowable stress (MPa): ");
    if (scanf("%lf", &allowable) != 1) { fprintf(stderr, "Invalid allowable stress.\n"); return 1; }
    if (!analyze_stress(force, area, allowable, &stress, &fos)) {
        fprintf(stderr, "Inputs must be finite and greater than zero.\n"); return 1;
    }
    printf("Calculated stress: %.4f MPa\n", stress);
    printf("Factor of safety: %.4f\n", fos);
    printf("Decision: %s (illustrative threshold 1.5)\n",
           fos >= MIN_FACTOR_OF_SAFETY ? "SAFE" : "REVIEW");
    return 0;
}
