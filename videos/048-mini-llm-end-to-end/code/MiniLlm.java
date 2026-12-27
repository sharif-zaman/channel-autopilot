import java.io.*;
import java.nio.file.*;
import java.util.*;

public class MiniLlm {
    static final String TEXT = "the cat sat on the mat. the cat ate the rat.";
    static final List<Character> VOCAB = new ArrayList<>();

    static double[] softmax(double[] z) {
        double max = Arrays.stream(z).max().getAsDouble(), sum = 0;
        double[] p = new double[z.length];
        for (int j = 0; j < z.length; j++) {
            p[j] = Math.exp(z[j] - max);
            sum += p[j];
        }
        for (int j = 0; j < z.length; j++) p[j] /= sum;
        return p;
    }

    static double train(double[][] w, int epochs) {
        int n = TEXT.length() - 1, v = w.length;
        double loss = 0;
        for (int e = 0; e < epochs; e++) {
            double[][] g = new double[v][v];
            loss = 0;
            for (int i = 0; i < n; i++) {
                int a = VOCAB.indexOf(TEXT.charAt(i));
                int b = VOCAB.indexOf(TEXT.charAt(i + 1));
                double[] p = softmax(w[a]);
                loss -= Math.log(p[b]);
                for (int j = 0; j < v; j++)
                    g[a][j] += p[j] - (j == b ? 1 : 0);
            }
            for (int r = 0; r < v; r++)
                for (int c = 0; c < v; c++) w[r][c] -= 0.5 * g[r][c] / n;
            loss /= n;
        }
        return loss;
    }

    static void save(double[][] w, Path f) throws IOException {
        try (DataOutputStream o =
                 new DataOutputStream(Files.newOutputStream(f))) {
            for (double[] row : w)
                for (double x : row) o.writeDouble(x);
        }
    }

    static double[][] load(Path f, int v) throws IOException {
        double[][] w = new double[v][v];
        try (DataInputStream in =
                 new DataInputStream(Files.newInputStream(f))) {
            for (double[] row : w)
                for (int j = 0; j < v; j++) row[j] = in.readDouble();
        }
        return w;
    }

    static String generate(double[][] w, int len, double temp, long seed) {
        Random rnd = new Random(seed);
        StringBuilder sb = new StringBuilder("t");
        while (sb.length() < len) {
            double[] z = w[VOCAB.indexOf(sb.charAt(sb.length() - 1))].clone();
            for (int j = 0; j < z.length; j++) z[j] /= temp;
            double[] p = softmax(z);
            double r = rnd.nextDouble();
            int k = 0;
            while (k < p.length - 1 && (r -= p[k]) > 0) k++;
            sb.append(VOCAB.get(k));
        }
        return sb.toString();
    }

    public static void main(String[] args) throws IOException {
        for (char c : TEXT.toCharArray())
            if (!VOCAB.contains(c)) VOCAB.add(c);
        int v = VOCAB.size();

        double[][] w = new double[v][v];
        double before = Math.exp(train(new double[v][v], 1));
        double loss = train(w, 400);
        System.out.printf("1. train: perplexity %.2f -> %.2f%n",
            before, Math.exp(loss));

        Path f = Files.createTempFile("mini", ".bin");
        save(w, f);
        System.out.println("2. save: " + Files.size(f) + " bytes");
        double[][] loaded = load(f, v);
        boolean same = Arrays.deepEquals(w, loaded);
        System.out.println("3. load: same weights = " + same);
        System.out.println("4. write: " + generate(loaded, 40, 0.8, 7));
        Files.delete(f);
    }
}
