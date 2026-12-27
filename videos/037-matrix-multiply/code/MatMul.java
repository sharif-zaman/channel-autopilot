import java.util.Random;

public class MatMul {
    static double[][] ijk(double[][] a, double[][] b, int n) {
        double[][] c = new double[n][n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                for (int k = 0; k < n; k++)
                    c[i][j] += a[i][k] * b[k][j];
        return c;
    }

    static double[][] ikj(double[][] a, double[][] b, int n) {
        double[][] c = new double[n][n];
        for (int i = 0; i < n; i++)
            for (int k = 0; k < n; k++) {
                double aik = a[i][k];
                for (int j = 0; j < n; j++)
                    c[i][j] += aik * b[k][j];
            }
        return c;
    }

    static double sum(double[][] m) {
        double s = 0;
        for (double[] row : m) for (double v : row) s += v;
        return s;
    }

    static double bestMs(boolean fast, double[][] a, double[][] b, int n) {
        double best = Double.MAX_VALUE;
        for (int r = 0; r < 4; r++) {
            long t = System.nanoTime();
            double[][] c = fast ? ikj(a, b, n) : ijk(a, b, n);
            best = Math.min(best, (System.nanoTime() - t) / 1e6);
            if (c[0][0] == 12345.6789) System.out.println();
        }
        return best;
    }

    public static void main(String[] args) {
        int n = 400;
        Random rnd = new Random(1);
        double[][] a = new double[n][n], b = new double[n][n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) {
                a[i][j] = rnd.nextInt(10);
                b[i][j] = rnd.nextInt(10);
            }
        boolean same = sum(ijk(a, b, n)) == sum(ikj(a, b, n));
        System.out.println("same result: " + same);
        double slow = bestMs(false, a, b, n);
        double fast = bestMs(true, a, b, n);
        System.out.printf("i-j-k order: %.0f ms%n", slow);
        System.out.printf("i-k-j order: %.0f ms%n", fast);
        System.out.printf("speedup: %.1fx%n", slow / fast);
    }
}
