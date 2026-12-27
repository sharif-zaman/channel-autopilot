import java.util.*;
import java.util.regex.*;

public class Eliza {
    static final String[][] RULES = {
        {"i need (.*)",
            "Why do you need %s?",
            "Would it really help you to get %s?"},
        {"i am (.*)",
            "How long have you been %s?",
            "Why do you think you are %s?"},
        {".*\\bmy (\\w+).*",
            "Tell me more about your %s.",
            "Why does your %s matter to you?"},
    };
    static final Map<String, String> SWAP =
        Map.of("my", "your", "me", "you", "i", "you", "am", "are");
    static final int[] used = new int[RULES.length];

    static String reflect(String text) {
        StringBuilder out = new StringBuilder();
        for (String w : text.split(" ")) {
            out.append(SWAP.getOrDefault(w, w)).append(' ');
        }
        return out.toString().trim();
    }

    static String reply(String input) {
        String text = input.toLowerCase().replaceAll("[^a-z ]", "").trim();
        for (int r = 0; r < RULES.length; r++) {
            Matcher m = Pattern.compile(RULES[r][0]).matcher(text);
            if (m.matches()) {
                int k = 1 + used[r]++ % (RULES[r].length - 1);
                String template = RULES[r][k];
                return String.format(template, reflect(m.group(1)));
            }
        }
        return "Please go on.";
    }

    public static void main(String[] args) {
        String[] lines = {"I need a vacation", "I am tired of my job",
            "My sister never listens", "The weather is nice", "I need rest"};
        for (String line : lines) {
            System.out.println("you:   " + line);
            System.out.println("eliza: " + reply(line));
        }
    }
}
