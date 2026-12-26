import java.util.*;

public class SemanticCache {
    static final Set<String> STOP = Set.of("a", "the", "is", "do", "i", "in", "to", "how");
    record Entry(Map<String, Double> vec, String answer) {}

    static Map<String, Double> embed(String text) {
        Map<String, Double> v = new HashMap<>();
        for (String w : text.toLowerCase().split("[^a-z]+")) {
            if (w.isEmpty() || STOP.contains(w)) continue;
            v.merge(w, 1.0, Double::sum);
        }
        return v;
    }

    static double cosine(Map<String, Double> a, Map<String, Double> b) {
        double dot = 0, na = 0, nb = 0;
        for (var e : a.entrySet()) {
            dot += e.getValue() * b.getOrDefault(e.getKey(), 0.0);
        }
        for (double x : a.values()) na += x * x;
        for (double x : b.values()) nb += x * x;
        return dot / (Math.sqrt(na) * Math.sqrt(nb));
    }

    public static void main(String[] args) {
        List<Entry> cache = new ArrayList<>();
        double threshold = 0.8;
        int modelCalls = 0;
        String[] questions = {
            "How do I reverse a string in Java?",
            "how to reverse a string in java",
            "What is a Java record?",
            "Reverse a Java string please",
            "What is a record in Java?"};

        for (String q : questions) {
            Map<String, Double> v = embed(q);
            double best = 0;
            Entry hit = null;
            for (Entry e : cache) {
                double sim = cosine(v, e.vec());
                if (sim > best) { best = sim; hit = e; }
            }
            if (hit != null && best >= threshold) {
                System.out.printf(Locale.US, "HIT  %.2f  %s%n", best, q);
            } else {
                modelCalls++;
                cache.add(new Entry(v, "answer " + modelCalls));
                System.out.printf(Locale.US, "MISS %.2f  %s%n", best, q);
            }
        }
        System.out.println("model calls: " + modelCalls + " of " + questions.length);
    }
}
