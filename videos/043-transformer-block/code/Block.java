import java.util.*;

public class Block {
    static final int D = 4, HIDDEN = 8;
    static double[][] wq = rand(D, D, 1), wk = rand(D, D, 2);
    static double[][] wv = rand(D, D, 3);
    static double[][] w1 = rand(D, HIDDEN, 4), w2 = rand(HIDDEN, D, 5);

    static double[][] rand(int r, int c, long seed) {
        Random rnd = new Random(seed);
        double[][] m = new double[r][c];
        for (double[] row : m)
            for (int j = 0; j < c; j++) row[j] = rnd.nextGaussian() * 0.5;
        return m;
    }

    static double[][] mul(double[][] a, double[][] b) {
        double[][] c = new double[a.length][b[0].length];
        for (int i = 0; i < a.length; i++)
            for (int k = 0; k < b.length; k++)
                for (int j = 0; j < b[0].length; j++)
                    c[i][j] += a[i][k] * b[k][j];
        return c;
    }

    static double[][] norm(double[][] x) {
        double[][] y = new double[x.length][D];
        for (int i = 0; i < x.length; i++) {
            double mean = Arrays.stream(x[i]).average().orElse(0), var = 0;
            for (double v : x[i]) var += (v - mean) * (v - mean);
            for (int j = 0; j < D; j++)
                y[i][j] = (x[i][j] - mean) / Math.sqrt(var / D + 1e-5);
        }
        return y;
    }

    static double[][] attention(double[][] x) {
        double[][] q = mul(x, wq), k = mul(x, wk), v = mul(x, wv);
        double[][] out = new double[x.length][D];
        for (int i = 0; i < x.length; i++) {
            double[] w = new double[i + 1];
            double sum = 0;
            for (int j = 0; j <= i; j++) {      // causal: only look back
                for (int d = 0; d < D; d++) w[j] += q[i][d] * k[j][d];
                w[j] = Math.exp(w[j] / Math.sqrt(D));
                sum += w[j];
            }
            for (int j = 0; j <= i; j++)
                for (int d = 0; d < D; d++) out[i][d] += w[j] / sum * v[j][d];
        }
        return out;
    }

    static double[][] add(double[][] a, double[][] b) {
        double[][] c = new double[a.length][D];
        for (int i = 0; i < a.length; i++)
            for (int j = 0; j < D; j++) c[i][j] = a[i][j] + b[i][j];
        return c;
    }

    static double[][] block(double[][] x) {
        double[][] h = add(x, attention(norm(x)));     // attention + residual
        double[][] up = mul(norm(h), w1);
        for (double[] row : up)
            for (int j = 0; j < HIDDEN; j++) row[j] = Math.max(0, row[j]);
        return add(h, mul(up, w2));                    // MLP + residual
    }

    public static void main(String[] args) {
        double[][] x = rand(3, D, 9);
        double[][] y = block(x);
        System.out.println("input " + x.length + "x" + x[0].length
            + " -> output " + y.length + "x" + y[0].length);
        double[][] x2 = new double[3][];
        for (int i = 0; i < 3; i++) x2[i] = x[i].clone();
        x2[2][0] += 1.0;                               // change the LAST token
        double[][] y2 = block(x2);
        System.out.println("first token output unchanged: "
            + Arrays.equals(y[0], y2[0]));
        System.out.println("last token output changed: "
            + !Arrays.equals(y[2], y2[2]));
        System.out.println("block changed the first token: "
            + !Arrays.equals(x[0], y[0]));
    }
}
