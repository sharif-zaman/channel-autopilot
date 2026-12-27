import java.util.*;

public class WordVectors {
    static final String[] SENTENCES = {
        "the car needs repair", "the automobile needs repair",
        "the car has a new engine", "the automobile has a new engine",
        "she drives the car to work", "she drives the automobile to work",
        "the dog barks at the cat", "the cat runs from the dog",
        "the dog has a new bone", "the cat has a new toy",
        "she walks the dog to the park", "she feeds the cat at home"};

    static double cosine(Map<String, Integer> a, Map<String, Integer> b) {
        double dot = 0, na = 0, nb = 0;
        for (var e : a.entrySet()) {
            dot += e.getValue() * b.getOrDefault(e.getKey(), 0);
        }
        for (int x : a.values()) na += x * x;
        for (int x : b.values()) nb += x * x;
        return dot / Math.sqrt(na * nb);
    }

    public static void main(String[] args) {
        Map<String, Map<String, Integer>> vec = new HashMap<>();
        for (String sentence : SENTENCES) {
            String[] w = sentence.split(" ");
            for (int i = 0; i < w.length; i++) {
                int from = Math.max(0, i - 2), to = Math.min(w.length - 1, i + 2);
                for (int j = from; j <= to; j++) {
                    if (j == i) continue;
                    var row = vec.computeIfAbsent(w[i], k -> new HashMap<>());
                    row.merge(w[j], 1, Integer::sum);
                }
            }
        }
        String[][] pairs = {{"car", "automobile"}, {"dog", "cat"}, {"car", "dog"}, {"car", "repair"}};
        for (String[] p : pairs) {
            double ctx = cosine(vec.get(p[0]), vec.get(p[1]));
            double hot = cosine(Map.of(p[0], 1), Map.of(p[1], 1));
            System.out.printf(Locale.US, "%-10s %-10s context %.2f, one-hot %.2f%n",
                p[0], p[1], ctx, hot);
        }
    }
}
