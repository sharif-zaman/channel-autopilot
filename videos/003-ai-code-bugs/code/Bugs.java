public class Bugs {

    static int passed = 0, failed = 0;

    static void check(String name, Object expected, Object actual) {
        boolean ok = expected.equals(actual);
        if (ok) passed++; else failed++;
        System.out.printf("%-4s %-22s expected %s, got %s%n", ok ? "PASS" : "FAIL", name, expected, actual);
    }

    // Bug 1: the sum overflows int before the division happens.
    static int midBuggy(int lo, int hi) { return (lo + hi) / 2; }
    static int midFixed(int lo, int hi) { return lo + (hi - lo) / 2; }

    // Bug 2: binary floating point cannot store 0.1 or 0.2 exactly.
    static double totalBuggy(double a, double b) { return a + b; }
    static long totalFixed(long centsA, long centsB) { return centsA + centsB; }

    // Bug 3: == on Integer compares references, and only small values are cached.
    static boolean sameBuggy(Integer a, Integer b) { return a == b; }
    static boolean sameFixed(Integer a, Integer b) { return a.equals(b); }

    // Bug 4: split drops trailing empty strings unless you pass a negative limit.
    static int fieldsBuggy(String csv) { return csv.split(",").length; }
    static int fieldsFixed(String csv) { return csv.split(",", -1).length; }

    // Bug 5: integer division rounds down, so the last partial page vanishes.
    static int pagesBuggy(int items, int size) { return items / size; }
    static int pagesFixed(int items, int size) { return (items + size - 1) / size; }

    public static void main(String[] args) {
        check("midpoint buggy", 2_050_000_000, midBuggy(2_000_000_000, 2_100_000_000));
        check("midpoint fixed", 2_050_000_000, midFixed(2_000_000_000, 2_100_000_000));

        check("money buggy", 0.30, totalBuggy(0.10, 0.20));
        check("money fixed (cents)", 30L, totalFixed(10, 20));

        check("same small buggy", true, sameBuggy(100, 100));
        check("same large buggy", true, sameBuggy(1000, 1000));
        check("same large fixed", true, sameFixed(1000, 1000));

        check("csv fields buggy", 4, fieldsBuggy("a,b,,"));
        check("csv fields fixed", 4, fieldsFixed("a,b,,"));

        check("pages buggy", 3, pagesBuggy(21, 10));
        check("pages fixed", 3, pagesFixed(21, 10));

        System.out.printf("%d passed, %d failed%n", passed, failed);
    }
}
