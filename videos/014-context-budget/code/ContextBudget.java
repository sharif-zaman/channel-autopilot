import java.util.*;

public class ContextBudget {
    static int tokens(String text) {
        return (int) Math.ceil(text.split("\\s+").length * 1.3);
    }

    public static void main(String[] args) {
        int window = 100;
        int reserveForAnswer = 40;
        String system = "You are a helpful Java tutor. Keep answers short.";
        List<String> history = List.of(
            "User: What is a record in Java?",
            "AI: A record is a compact class for immutable data with generated accessors.",
            "User: Can a record have methods?",
            "AI: Yes. You can add methods, static fields and a compact constructor.",
            "User: Show me a record with validation.",
            "AI: Put the checks in the compact constructor and throw on bad input.");

        int budget = window - reserveForAnswer - tokens(system);
        Deque<String> kept = new ArrayDeque<>();
        int used = 0;
        for (int i = history.size() - 1; i >= 0; i--) {
            int cost = tokens(history.get(i));
            if (used + cost > budget) break;
            kept.addFirst(history.get(i));
            used += cost;
        }

        System.out.println("window " + window + ", answer reserve " + reserveForAnswer
            + ", system " + tokens(system));
        System.out.println("history budget: " + budget + " tokens");
        System.out.println("kept " + kept.size() + " of " + history.size()
            + " messages (" + used + " tokens)");
        System.out.println("oldest kept: " + kept.peekFirst());
    }
}
