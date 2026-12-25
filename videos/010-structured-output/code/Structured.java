import java.util.*;
import java.util.regex.*;

public class Structured {
    record Ticket(String category, int priority) {}

    static final Set<String> CATEGORIES = new TreeSet<>(Set.of("billing", "bug", "feature"));

    // Parse and validate. Throws with a message the model can act on.
    static final Pattern SHAPE = Pattern.compile(
        "\\{\\s*\"category\"\\s*:\\s*\"(\\w+)\"\\s*,"
        + "\\s*\"priority\"\\s*:\\s*(\\d+)\\s*\\}");

    static Ticket parse(String reply) {
        Matcher m = SHAPE.matcher(reply);
        if (!m.find()) {
            throw new IllegalArgumentException("Reply is not the JSON object I asked for");
        }
        String category = m.group(1);
        int priority = Integer.parseInt(m.group(2));
        if (!CATEGORIES.contains(category)) {
            throw new IllegalArgumentException("category must be one of " + CATEGORIES);
        }
        if (priority < 1 || priority > 3) {
            throw new IllegalArgumentException("priority must be 1, 2 or 3");
        }
        return new Ticket(category, priority);
    }

    // A scripted stand-in for a real model: wrong twice, then right.
    static final String[] REPLIES = {
        "Sure! This looks like a billing problem, fairly urgent.",
        "{\"category\": \"payment\", \"priority\": 2}",
        "{\"category\": \"billing\", \"priority\": 2}"};

    public static void main(String[] args) {
        int maxAttempts = 3;
        String feedback = "";
        for (int attempt = 1; attempt <= maxAttempts; attempt++) {
            String reply = REPLIES[attempt - 1];
            try {
                Ticket t = parse(reply);
                System.out.println("attempt " + attempt + ": OK " + t);
                return;
            } catch (IllegalArgumentException e) {
                feedback = e.getMessage();
                System.out.println("attempt " + attempt + ": rejected, " + feedback);
            }
        }
        System.out.println("gave up after " + maxAttempts + " attempts");
    }
}
