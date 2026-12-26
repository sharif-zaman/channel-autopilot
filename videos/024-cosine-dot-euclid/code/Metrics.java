import java.util.*;

public class Metrics {
    static double dot(float[] a, float[] b) {
        double s = 0;
        for (int i = 0; i < a.length; i++) s += a[i] * b[i];
        return s;
    }

    static double[] scores(float[] q, float[][] data, String metric) {
        double[] out = new double[data.length];
        for (int i = 0; i < data.length; i++) {
            double d = dot(q, data[i]);
            double qq = dot(q, q), xx = dot(data[i], data[i]);
            out[i] = switch (metric) {
                case "dot" -> d;
                case "cosine" -> d / Math.sqrt(qq * xx);
                default -> -(qq - 2 * d + xx);
            };
        }
        return out;
    }

    static Set<Integer> top(double[] s, int k) {
        Integer[] idx = new Integer[s.length];
        for (int i = 0; i < idx.length; i++) idx[i] = i;
        Arrays.sort(idx, (a, b) -> Double.compare(s[b], s[a]));
        return new HashSet<>(Arrays.asList(idx).subList(0, k));
    }

    static float[][] make(Random rnd, int n, int dim, boolean unit) {
        float[][] v = new float[n][dim];
        for (float[] x : v) {
            double norm = 0;
            for (int i = 0; i < dim; i++) { x[i] = (float) rnd.nextGaussian(); norm += x[i] * x[i]; }
            double scale = unit ? 1 / Math.sqrt(norm) : Math.exp(rnd.nextGaussian() * 0.5);
            for (int i = 0; i < dim; i++) x[i] *= (float) scale;
        }
        return v;
    }

    static void compare(String label, boolean unit) {
        Random rnd = new Random(9);
        float[][] data = make(rnd, 2000, 32, unit);
        float[][] queries = make(rnd, 100, 32, unit);
        double cd = 0, ce = 0, de = 0;
        for (float[] q : queries) {
            Set<Integer> c = top(scores(q, data, "cosine"), 10);
            Set<Integer> d = top(scores(q, data, "dot"), 10);
            Set<Integer> e = top(scores(q, data, "euclid"), 10);
            cd += overlap(c, d); ce += overlap(c, e); de += overlap(d, e);
        }
        int n = queries.length;
        System.out.printf(Locale.US, "%s: cosine/dot %.1f, cosine/euclid %.1f, dot/euclid %.1f (of 10)%n",
            label, cd / n, ce / n, de / n);
    }

    static int overlap(Set<Integer> a, Set<Integer> b) {
        Set<Integer> copy = new HashSet<>(a);
        copy.retainAll(b);
        return copy.size();
    }

    public static void main(String[] args) {
        compare("different lengths", false);
        compare("all length 1    ", true);
    }
}
