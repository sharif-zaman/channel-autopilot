import java.util.*;

public class Rag {
    static Map<String, Integer> vectorize(String text) {
        Map<String, Integer> v = new HashMap<>();
        for (String w : text.toLowerCase().split("[^a-z]+")) {
            if (w.length() > 2) v.merge(w, 1, Integer::sum);
        }
        return v;
    }

    static double cosine(Map<String, Integer> a, Map<String, Integer> b) {
        double dot = 0, na = 0, nb = 0;
        for (var e : a.entrySet()) {
            dot += e.getValue() * b.getOrDefault(e.getKey(), 0);
            na += e.getValue() * e.getValue();
        }
        for (int x : b.values()) nb += x * x;
        return dot == 0 ? 0 : dot / Math.sqrt(na * nb);
    }

    static List<String> retrieve(List<String> chunks, String question, int k) {
        var q = vectorize(question);
        return chunks.stream()
            .sorted(Comparator.comparingDouble((String c) -> -cosine(vectorize(c), q)))
            .limit(k).toList();
    }

    static String buildPrompt(List<String> context, String question) {
        StringBuilder sb = new StringBuilder(
            "Answer using only the context below.\n\nContext:\n");
        for (String c : context) sb.append("- ").append(c).append("\n");
        return sb.append("\nQuestion: ").append(question).toString();
    }

    public static void main(String[] args) {
        List<String> chunks = List.of(
            "Refunds are available within 30 days of purchase with a receipt.",
            "Standard shipping takes 5 business days inside the country.",
            "Gift cards never expire and cannot be exchanged for cash.",
            "To reset your password, use the link on the sign in page.",
            "Express shipping takes 2 business days and costs extra.");
        String question = "How many days does shipping take?";
        List<String> top = retrieve(chunks, question, 2);
        System.out.println("retrieved " + top.size() + " of " + chunks.size() + " chunks");
        System.out.println(buildPrompt(top, question));
    }
}
