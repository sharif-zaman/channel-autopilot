import java.util.*;

public class MemoryDemo {
    static final int DIM = 32;

    static double dot(double[] a, double[] b) {
        double s = 0;
        for (int i = 0; i < a.length; i++) {
            s += a[i] * b[i];
        }
        return s;
    }

    static double cosine(double[] a, double[] b) {
        return dot(a, b) / Math.sqrt(dot(a, a) * dot(b, b));
    }

    static double[] randomWord(Random rnd) {
        double[] v = new double[DIM];
        for (int i = 0; i < DIM; i++) {
            v[i] = rnd.nextGaussian();
        }
        return v;
    }

    static double[] compressedMemory(List<double[]> words) {
        double[] state = new double[DIM];
        for (double[] w : words) {
            for (int i = 0; i < DIM; i++) {
                state[i] = 0.7 * state[i] + 0.3 * w[i];
            }
        }
        return state;
    }

    static double[] lookBack(List<double[]> words, double[] query) {
        double[] weights = new double[words.size()];
        double sum = 0;
        for (int i = 0; i < weights.length; i++) {
            weights[i] = Math.exp(dot(query, words.get(i)) / Math.sqrt(DIM));
            sum += weights[i];
        }
        double[] mix = new double[DIM];
        for (int i = 0; i < weights.length; i++) {
            double share = weights[i] / sum;
            for (int d = 0; d < DIM; d++) mix[d] += share * words.get(i)[d];
        }
        return mix;
    }

    public static void main(String[] args) {
        for (int n : new int[] {3, 6, 12, 24, 48}) {
            Random rnd = new Random(2);
            List<double[]> words = new ArrayList<>();
            for (int i = 0; i < n; i++) {
                words.add(randomWord(rnd));
            }
            double[] first = words.get(0);
            double rnn = cosine(compressedMemory(words), first);
            double att = cosine(lookBack(words, first), first);
            System.out.printf(Locale.US,
                "%2d words: memory %5.2f, look-back %.2f (similarity to word 1)%n",
                n, rnn, att);
        }
    }
}
