import java.util.*;

public class BitsCompared {
    static float[] roundTrip(float[] w, int maxLevel, int group) {
        float[] out = new float[w.length];
        for (int start = 0; start < w.length; start += group) {
            int end = Math.min(w.length, start + group);
            float maxAbs = 0;
            for (int i = start; i < end; i++) {
                maxAbs = Math.max(maxAbs, Math.abs(w[i]));
            }
            float scale = maxAbs / maxLevel;
            for (int i = start; i < end; i++) {
                out[i] = Math.round(w[i] / scale) * scale;
            }
        }
        return out;
    }

    static void report(String label, float[] w, float[] q, float[][] inputs, double bitsPerWeight) {
        double abs = 0, sq = 0;
        for (int i = 0; i < w.length; i++) abs += Math.abs(w[i] - q[i]);
        for (float[] x : inputs) {
            double exact = 0, approx = 0;
            for (int i = 0; i < w.length; i++) {
                exact += w[i] * x[i];
                approx += q[i] * x[i];
            }
            sq += (exact - approx) * (exact - approx);
        }
        System.out.printf(Locale.US, "%-14s %4.1f bits/weight  mean error %.5f  dot error %.4f%n",
            label, bitsPerWeight, abs / w.length, Math.sqrt(sq / inputs.length));
    }

    public static void main(String[] args) {
        Random rnd = new Random(3);
        int n = 4096;
        float[] w = new float[n];
        for (int i = 0; i < n; i++) w[i] = (float) (rnd.nextGaussian() * 0.05);
        for (int i = 0; i < n; i += 512) w[i] *= 12;

        float[][] inputs = new float[200][n];
        for (float[] x : inputs) {
            for (int i = 0; i < n; i++) x[i] = (float) rnd.nextGaussian();
        }

        report("int8 whole", w, roundTrip(w, 127, n), inputs, 8.0);
        report("int4 whole", w, roundTrip(w, 7, n), inputs, 4.0);
        report("int4 groups 32", w, roundTrip(w, 7, 32), inputs, 4.0 + 32.0 / 32);
    }
}
