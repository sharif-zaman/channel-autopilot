import java.util.Random;

public class Sampler {

    // Turn raw model scores (logits) into probabilities.
    static double[] softmax(double[] logits, double temperature) {
        double max = Double.NEGATIVE_INFINITY;
        for (double x : logits) max = Math.max(max, x);
        double[] p = new double[logits.length];
        double sum = 0;
        for (int i = 0; i < logits.length; i++) {
            p[i] = Math.exp((logits[i] - max) / temperature);
            sum += p[i];
        }
        for (int i = 0; i < p.length; i++) p[i] /= sum;
        return p;
    }

    // Keep only the k most likely words, then renormalise.
    static double[] topK(double[] p, int k) {
        double[] sorted = p.clone();
        java.util.Arrays.sort(sorted);
        double cutoff = sorted[sorted.length - k];
        double[] out = new double[p.length];
        double sum = 0;
        for (int i = 0; i < p.length; i++) {
            if (p[i] >= cutoff) { out[i] = p[i]; sum += p[i]; }
        }
        for (int i = 0; i < out.length; i++) out[i] /= sum;
        return out;
    }

    // Draw one index according to the probabilities.
    static int sample(double[] p, Random rng) {
        double r = rng.nextDouble(), acc = 0;
        for (int i = 0; i < p.length; i++) {
            acc += p[i];
            if (r < acc) return i;
        }
        return p.length - 1;
    }

    public static void main(String[] args) {
        String[] words = {"the", "a", "cat", "dog", "sat", "on", "mat", "ran"};
        double[] logits = {3.1, 2.4, 1.9, 1.7, 1.2, 0.8, 0.3, -0.5};

        for (double t : new double[] {0.2, 1.0, 1.5}) {
            double[] p = softmax(logits, t);
            int[] counts = new int[words.length];
            Random rng = new Random(42);
            for (int n = 0; n < 1000; n++) counts[sample(p, rng)]++;
            System.out.printf("temperature %.1f%n", t);
            for (int i = 0; i < 4; i++) {
                System.out.printf("  %-4s p=%.3f  picked %4d of 1000%n", words[i], p[i], counts[i]);
            }
        }

        double[] p = topK(softmax(logits, 1.0), 3);
        System.out.printf("top-3 at 1.0: the=%.3f a=%.3f cat=%.3f%n", p[0], p[1], p[2]);
    }
}
