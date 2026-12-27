import java.util.*;

public class Perplexity {
    static final String TRAIN = "the cat sat on the mat. the cat ate the rat.";
    static final String TEST = "a cat sat on it. the mat is on the rat.";
    static final List<Character> VOCAB = new ArrayList<>();

    static double[][] fit(String text) {
        int v = VOCAB.size();
        double[][] p = new double[v][v];
        for (double[] row : p) Arrays.fill(row, 1.0);      // add-one smoothing
        for (int i = 0; i + 1 < text.length(); i++) {
            int a = VOCAB.indexOf(text.charAt(i));
            int b = VOCAB.indexOf(text.charAt(i + 1));
            p[a][b]++;
        }
        for (double[] row : p) {
            double sum = Arrays.stream(row).sum();
            for (int j = 0; j < v; j++) row[j] /= sum;
        }
        return p;
    }

    static double perplexity(double[][] p, String text) {
        double loss = 0;
        for (int i = 0; i + 1 < text.length(); i++)
            loss -= Math.log(p[VOCAB.indexOf(text.charAt(i))]
                              [VOCAB.indexOf(text.charAt(i + 1))]);
        return Math.exp(loss / (text.length() - 1));
    }

    public static void main(String[] args) {
        for (char c : (TRAIN + TEST).toCharArray())
            if (!VOCAB.contains(c)) VOCAB.add(c);
        int v = VOCAB.size();
        double[][] model = fit(TRAIN);
        double[][] uniform = new double[v][v];
        for (double[] row : uniform) Arrays.fill(row, 1.0 / v);

        System.out.printf("vocabulary: %d characters%n", v);
        System.out.printf("random guessing: perplexity %.2f%n",
            perplexity(uniform, TEST));
        System.out.printf("model on its training text: perplexity %.2f%n",
            perplexity(model, TRAIN));
        System.out.printf("model on new text: perplexity %.2f%n",
            perplexity(model, TEST));
    }
}
