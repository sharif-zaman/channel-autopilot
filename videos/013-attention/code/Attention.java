import java.util.*;

public class Attention {
    static double dot(double[] a, double[] b) {
        double s = 0;
        for (int i = 0; i < a.length; i++) s += a[i] * b[i];
        return s;
    }

    static double[] softmax(double[] x) {
        double max = Arrays.stream(x).max().getAsDouble();
        double sum = 0;
        double[] e = new double[x.length];
        for (int i = 0; i < x.length; i++) {
            e[i] = Math.exp(x[i] - max);
            sum += e[i];
        }
        for (int i = 0; i < x.length; i++) e[i] /= sum;
        return e;
    }

    public static void main(String[] args) {
        String[] words = {"the", "cat", "sat"};
        double[][] keys = {{0.1, 0.0, 0.1}, {1.0, 0.8, 0.0}, {0.2, 0.1, 0.9}};
        double[][] values = {{0.0, 0.1}, {1.0, 0.0}, {0.0, 1.0}};
        double[] query = {1.0, 1.0, 0.0};

        double[] scores = new double[words.length];
        for (int i = 0; i < words.length; i++) {
            scores[i] = dot(query, keys[i]) / Math.sqrt(query.length);
        }
        double[] weights = softmax(scores);

        double[] mixed = new double[2];
        for (int i = 0; i < words.length; i++) {
            for (int d = 0; d < 2; d++) mixed[d] += weights[i] * values[i][d];
        }

        for (int i = 0; i < words.length; i++) {
            System.out.printf(Locale.US, "%-4s score %.2f  weight %.2f%n", words[i], scores[i], weights[i]);
        }
        System.out.printf(Locale.US, "output: [%.2f, %.2f]%n", mixed[0], mixed[1]);
    }
}
