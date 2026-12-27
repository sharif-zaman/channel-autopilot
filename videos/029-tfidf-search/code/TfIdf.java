import java.util.*;

public class TfIdf {
    static final String[] DOCS = {
        "the java compiler checks the code before the program runs",
        "the cat sat on the mat and the dog sat on the rug",
        "a java program runs on the java virtual machine",
        "the car needs repair after the long trip",
        "the mechanic will fix the car engine today",
        "the weather is warm and the garden is green"};

    static List<String> tokens(String s) {
        return Arrays.asList(s.toLowerCase().split(" "));
    }

    static double idf(String word) {
        int df = 0;
        for (String d : DOCS) {
            if (tokens(d).contains(word)) df++;
        }
        return df == 0 ? 0 : Math.log((double) DOCS.length / df);
    }

    static void search(String query) {
        System.out.println("query: " + query);
        double[] raw = new double[DOCS.length];
        double[] weighted = new double[DOCS.length];
        for (String q : tokens(query)) {
            for (int d = 0; d < DOCS.length; d++) {
                int tf = Collections.frequency(tokens(DOCS[d]), q);
                raw[d] += tf;
                weighted[d] += tf * idf(q);
            }
        }
        print("  counts ", raw);
        print("  tf-idf ", weighted);
    }

    static void print(String label, double[] scores) {
        Integer[] order = new Integer[scores.length];
        for (int i = 0; i < order.length; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Double.compare(scores[b], scores[a]));
        StringBuilder sb = new StringBuilder(label);
        for (int i = 0; i < 3; i++) {
            if (scores[order[i]] > 0) {
                double sc = scores[order[i]];
                sb.append(String.format(Locale.US, " doc%d=%.1f", order[i], sc));
            }
        }
        System.out.println(sb);
    }

    public static void main(String[] args) {
        search("the java compiler");
        search("automobile repair");
    }
}
