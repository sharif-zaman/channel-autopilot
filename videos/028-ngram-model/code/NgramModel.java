import java.util.*;

public class NgramModel {
    static final String TEXT = "the compiler reads the code and the code runs on the machine "
        + "the machine runs the code fast the team reads the code and the team tests the code "
        + "the test finds a bug and the team fixes the bug the bug is small and the fix is quick "
        + "the compiler reads the fix and the machine runs the fix the code is clean and the test "
        + "is green the team ships the code and the users run the code";

    static String generate(String[] words, int order, int length, long seed) {
        Random rnd = new Random(seed);
        Map<String, List<String>> next = new HashMap<>();
        for (int i = 0; i + order < words.length; i++) {
            String[] part = Arrays.copyOfRange(words, i, i + order);
            String context = String.join(" ", part);
            next.computeIfAbsent(context, k -> new ArrayList<>())
                .add(words[i + order]);
        }
        List<String> out = new ArrayList<>();
        int start = rnd.nextInt(words.length - order);
        for (int i = 0; i < order; i++) out.add(words[start + i]);
        while (out.size() < length) {
            List<String> tail = out.subList(out.size() - order, out.size());
            String context = String.join(" ", tail);
            List<String> options = next.getOrDefault(context, List.of());
            if (options.isEmpty()) break;
            out.add(options.get(rnd.nextInt(options.size())));
        }
        return String.join(" ", out);
    }

    static String generateRandom(String[] words, int length, long seed) {
        Random rnd = new Random(seed);
        List<String> out = new ArrayList<>();
        for (int i = 0; i < length; i++) {
            out.add(words[rnd.nextInt(words.length)]);
        }
        return String.join(" ", out);
    }

    static int copied(String generated) {
        String[] g = generated.split(" ");
        int count = 0;
        for (int i = 0; i + 4 <= g.length; i++) {
            String run = String.join(" ", Arrays.copyOfRange(g, i, i + 4));
            if (TEXT.contains(run)) count++;
        }
        return count;
    }

    public static void main(String[] args) {
        String[] words = TEXT.split(" ");
        for (int order = 0; order <= 3; order++) {
            String text = order == 0
                ? generateRandom(words, 12, 4)
                : generate(words, order, 12, 4);
            System.out.println("order " + order + ": " + text);
            System.out.println("         copied 4-word runs: "
                + copied(text) + " of 9");
        }
    }
}
