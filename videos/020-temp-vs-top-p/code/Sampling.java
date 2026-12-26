import java.util.*;

public class Sampling {
    static final String[] WORDS = {"the", "a", "cat", "dog", "sat", "ran", "on", "mat", "moon", "zebra"};
    static final double[] LOGITS = {4.0, 3.5, 3.0, 2.6, 2.0, 1.5, 1.0, 0.5, -0.5, -1.0};

    static double[] probs(double temperature) {
        double[] p = new double[LOGITS.length];
        double sum = 0;
        for (int i = 0; i < p.length; i++) {
            p[i] = Math.exp(LOGITS[i] / temperature);
            sum += p[i];
        }
        for (int i = 0; i < p.length; i++) p[i] /= sum;
        return p;
    }

    static double[] topP(double[] p, double topP) {
        Integer[] order = new Integer[p.length];
        for (int i = 0; i < p.length; i++) order[i] = i;
        Arrays.sort(order, (x, y) -> Double.compare(p[y], p[x]));
        double[] kept = new double[p.length];
        double cum = 0, sum = 0;
        for (int idx : order) {
            kept[idx] = p[idx];
            sum += p[idx];
            cum += p[idx];
            if (cum >= topP) break;
        }
        for (int i = 0; i < kept.length; i++) kept[i] /= sum;
        return kept;
    }

    static void run(String label, double temperature, double topP) {
        double[] p = probs(temperature);
        if (topP < 1.0) p = topP(p, topP);
        Random rnd = new Random(5);
        int[] counts = new int[p.length];
        for (int n = 0; n < 10000; n++) {
            double r = rnd.nextDouble(), cum = 0;
            for (int i = 0; i < p.length; i++) {
                cum += p[i];
                if (r < cum || i == p.length - 1) { counts[i]++; break; }
            }
        }
        int distinct = 0, tail = 0;
        for (int i = 0; i < p.length; i++) {
            if (counts[i] > 0) distinct++;
            if (i >= 5) tail += counts[i];
        }
        System.out.printf(Locale.US, "%-18s top word %4.1f%%  distinct %2d  odd picks %4.1f%%%n",
            label, counts[0] / 100.0, distinct, tail / 100.0);
    }

    public static void main(String[] args) {
        run("temp 0.5", 0.5, 1.0);
        run("temp 1.0", 1.0, 1.0);
        run("temp 2.0", 2.0, 1.0);
        run("temp 2.0, top-p 0.9", 2.0, 0.9);
        run("temp 1.0, top-p 0.9", 1.0, 0.9);
    }
}
