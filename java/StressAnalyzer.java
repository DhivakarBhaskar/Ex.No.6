import java.util.InputMismatchException;
import java.util.Scanner;

/** Educational axial stress and factor-of-safety calculator. */
public class StressAnalyzer {
    private static final double MIN_FACTOR_OF_SAFETY = 1.5;
    private static final class Result {
        final double stressMpa;
        final double factorOfSafety;
        Result(double stressMpa, double factorOfSafety) {
            this.stressMpa = stressMpa; this.factorOfSafety = factorOfSafety;
        }
    }
    private static Result analyze(double forceN, double areaMm2, double allowableMpa) {
        if (!Double.isFinite(forceN) || !Double.isFinite(areaMm2) || !Double.isFinite(allowableMpa))
            throw new IllegalArgumentException("Inputs must be finite.");
        if (forceN <= 0 || areaMm2 <= 0 || allowableMpa <= 0)
            throw new IllegalArgumentException("Inputs must be greater than zero.");
        double stress = forceN / areaMm2;
        return new Result(stress, allowableMpa / stress);
    }
    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.println("BEAM STRESS ANALYZER (EDUCATIONAL)");
            System.out.print("Axial force (N): "); double force = scanner.nextDouble();
            System.out.print("Area (mm^2): "); double area = scanner.nextDouble();
            System.out.print("Allowable stress (MPa): "); double allowable = scanner.nextDouble();
            Result result = analyze(force, area, allowable);
            System.out.printf("Calculated stress: %.4f MPa%n", result.stressMpa);
            System.out.printf("Factor of safety: %.4f%n", result.factorOfSafety);
            System.out.println("Decision: " +
                (result.factorOfSafety >= MIN_FACTOR_OF_SAFETY ? "SAFE" : "REVIEW") +
                " (illustrative threshold 1.5)");
        } catch (InputMismatchException ex) {
            System.err.println("Invalid input: enter numeric values."); System.exit(1);
        } catch (IllegalArgumentException ex) {
            System.err.println("Invalid input: " + ex.getMessage()); System.exit(1);
        }
    }
}
