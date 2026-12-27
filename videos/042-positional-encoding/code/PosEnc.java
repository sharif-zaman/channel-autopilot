import java.util.*;

public class PosEnc {
    static double[] pe(int pos, int dim) {
        double[] v = new double[dim];
        for (int i = 0; i < dim; i += 2) {
            double angle = pos / Math.pow(10000, (double) i / dim);
            v[i] = Math.sin(angle);
            v[i + 1] = Math.cos(angle);
        }
        return v;
    }

    static double dot(double[] a, double[] b) {
        double s = 0;
        for (int i = 0; i < a.length; i++) s += a[i] * b[i];
        return s;
    }

    public static void main(String[] args) {
        int dim = 8;
        Random rnd = new Random(3);
        Map<String, double[]> emb = new HashMap<>();
        for (String w : new String[]{"dog", "bites", "man"}) {
            double[] v = new double[dim];
            for (int j = 0; j < dim; j++) v[j] = rnd.nextGaussian();
            emb.put(w, v);
        }
        // "dog" is first in "dog bites man", last in "man bites dog"
        boolean plain = close(input(emb, "dog", 0, false),
                              input(emb, "dog", 2, false));
        boolean withPos = close(input(emb, "dog", 0, true),
                                input(emb, "dog", 2, true));
        System.out.println("no positions: dog looks the same first or last: "
            + plain);
        System.out.println("with positions: dog looks the same first or last: "
            + withPos);
        for (int pos = 0; pos < 3; pos++) {
            StringBuilder sb = new StringBuilder("pos " + pos + ":");
            for (double x : pe(pos, 4)) sb.append(String.format(" %5.2f", x));
            System.out.println(sb);
        }
        for (int other : new int[]{1, 10, 50})
            System.out.printf("similarity pos 0 vs %d: %.2f%n",
                other, dot(pe(0, 64), pe(other, 64)));
    }

    static boolean close(double[] x, double[] y) {
        for (int i = 0; i < x.length; i++)
            if (Math.abs(x[i] - y[i]) > 1e-9) return false;
        return true;
    }

    static double[] input(Map<String, double[]> emb, String w,
                          int pos, boolean usePos) {
        double[] e = emb.get(w), r = e.clone();
        if (usePos) {
            double[] q = pe(pos, e.length);
            for (int i = 0; i < r.length; i++) r[i] += q[i];
        }
        return r;
    }
}
