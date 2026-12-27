import java.util.*;

public class KvCache {
    static final int D = 8;
    static double[][] wq = rand(1), wk = rand(2), wv = rand(3);
    static long projections = 0;

    static double[][] rand(long seed) {
        Random rnd = new Random(seed);
        double[][] m = new double[D][D];
        for (double[] row : m)
            for (int j = 0; j < D; j++) row[j] = rnd.nextGaussian() * 0.5;
        return m;
    }

    static double[] vecMat(double[] x, double[][] w) {
        projections++;
        double[] y = new double[D];
        for (int i = 0; i < D; i++)
            for (int j = 0; j < D; j++) y[j] += x[i] * w[i][j];
        return y;
    }

    static double[] attend(double[] q, List<double[]> ks, List<double[]> vs) {
        double[] w = new double[ks.size()];
        double sum = 0;
        for (int j = 0; j < w.length; j++) {
            for (int d = 0; d < D; d++) w[j] += q[d] * ks.get(j)[d];
            w[j] = Math.exp(w[j] / Math.sqrt(D));
            sum += w[j];
        }
        double[] out = new double[D];
        for (int j = 0; j < w.length; j++)
            for (int d = 0; d < D; d++) out[d] += w[j] / sum * vs.get(j)[d];
        return out;
    }

    public static void main(String[] args) {
        int steps = 64;
        Random rnd = new Random(5);
        double[][] xs = new double[steps][D];
        for (double[] x : xs)
            for (int d = 0; d < D; d++) x[d] = rnd.nextGaussian();

        double[][] plain = new double[steps][];
        projections = 0;
        for (int t = 0; t < steps; t++) {            // no cache: redo all
            List<double[]> ks = new ArrayList<>(), vs = new ArrayList<>();
            for (int j = 0; j <= t; j++) {
                ks.add(vecMat(xs[j], wk));
                vs.add(vecMat(xs[j], wv));
            }
            plain[t] = attend(vecMat(xs[t], wq), ks, vs);
        }
        long without = projections;

        double[][] cached = new double[steps][];
        projections = 0;
        List<double[]> ks = new ArrayList<>(), vs = new ArrayList<>();
        for (int t = 0; t < steps; t++) {            // cache: add one K, V
            ks.add(vecMat(xs[t], wk));
            vs.add(vecMat(xs[t], wv));
            cached[t] = attend(vecMat(xs[t], wq), ks, vs);
        }
        long with = projections;

        boolean same = true;
        for (int t = 0; t < steps; t++)
            for (int d = 0; d < D; d++)
                if (Math.abs(plain[t][d] - cached[t][d]) > 1e-9) same = false;
        System.out.println("same outputs: " + same);
        System.out.println("projections without cache: " + without);
        System.out.println("projections with cache: " + with);
        System.out.println("cache holds " + 2 * steps * D + " numbers");
    }
}
