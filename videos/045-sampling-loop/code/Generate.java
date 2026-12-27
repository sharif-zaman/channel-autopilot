import java.util.*;

public class Generate {
    static final String TEXT = "the cat sat on the mat. the cat ate the rat.";
    static final List<Character> VOCAB = new ArrayList<>();
    static double[][] counts;

    static char pick(char prev, double temp, Random rnd) {
        double[] c = counts[VOCAB.indexOf(prev)];
        if (temp == 0) {                               // greedy
            int best = 0;
            for (int j = 1; j < c.length; j++) if (c[j] > c[best]) best = j;
            return VOCAB.get(best);
        }
        double[] w = new double[c.length];
        double sum = 0;
        for (int j = 0; j < c.length; j++) {
            w[j] = c[j] == 0 ? 0 : Math.pow(c[j], 1 / temp);
            sum += w[j];
        }
        double r = rnd.nextDouble() * sum;
        for (int j = 0; j < w.length; j++) {
            r -= w[j];
            if (r <= 0) return VOCAB.get(j);
        }
        return VOCAB.get(w.length - 1);
    }

    static String generate(char start, int n, double temp, long seed) {
        Random rnd = new Random(seed);
        StringBuilder sb = new StringBuilder().append(start);
        for (int i = 1; i < n; i++)
            sb.append(pick(sb.charAt(sb.length() - 1), temp, rnd));
        return sb.toString();
    }

    public static void main(String[] args) {
        for (char c : TEXT.toCharArray())
            if (!VOCAB.contains(c)) VOCAB.add(c);
        int v = VOCAB.size();
        counts = new double[v][v];
        for (int i = 0; i + 1 < TEXT.length(); i++)
            counts[VOCAB.indexOf(TEXT.charAt(i))]
                  [VOCAB.indexOf(TEXT.charAt(i + 1))]++;

        System.out.println("greedy : " + generate('t', 40, 0, 1));
        System.out.println("temp 0.5: " + generate('t', 40, 0.5, 1));
        System.out.println("temp 1.0: " + generate('t', 40, 1.0, 1));
        System.out.println("temp 2.0: " + generate('t', 40, 2.0, 1));
    }
}
