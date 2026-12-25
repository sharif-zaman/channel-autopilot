import java.util.*;

public class Bpe {
    static List<String> split(String word) {
        List<String> t = new ArrayList<>();
        for (char c : word.toCharArray()) t.add(String.valueOf(c));
        return t;
    }

    static String mostFrequentPair(List<List<String>> words) {
        Map<String, Integer> counts = new LinkedHashMap<>();
        for (var w : words)
            for (int i = 0; i + 1 < w.size(); i++) {
                counts.merge(w.get(i) + " " + w.get(i + 1), 1, Integer::sum);
            }
        return counts.entrySet().stream().max(Map.Entry.comparingByValue()).get().getKey();
    }

    static void merge(List<String> w, String a, String b) {
        for (int i = 0; i + 1 < w.size(); i++) {
            if (w.get(i).equals(a) && w.get(i + 1).equals(b)) {
                w.set(i, a + b);
                w.remove(i + 1);
            }
        }
    }

    public static void main(String[] args) {
        String[] corpus = {"low", "low", "low", "lower", "lowest", "newer", "newest", "wider"};
        List<List<String>> words = new ArrayList<>();
        for (String w : corpus) words.add(split(w));

        List<String[]> rules = new ArrayList<>();
        for (int round = 1; round <= 4; round++) {
            String pair = mostFrequentPair(words);
            String[] p = pair.split(" ");
            rules.add(p);
            for (var w : words) merge(w, p[0], p[1]);
            System.out.println("merge " + round + ": " + p[0] + " + " + p[1] + " -> " + p[0] + p[1]);
        }

        for (String word : new String[]{"lowest", "newest", "zebra"}) {
            List<String> t = split(word);
            for (String[] r : rules) merge(t, r[0], r[1]);
            System.out.println(word + " -> " + t + " (" + t.size() + " tokens)");
        }
    }
}
