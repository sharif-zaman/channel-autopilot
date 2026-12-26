import java.util.*;

public class BeamSearch {
    static final Map<String, Map<String, Double>> NEXT = Map.of(
        "I", Map.of("will", 0.5, "can", 0.4, "may", 0.1),
        "will", Map.of("try", 0.34, "go", 0.33, "see", 0.33),
        "can", Map.of("help", 0.9, "try", 0.05, "go", 0.05),
        "may", Map.of("help", 0.6, "try", 0.2, "go", 0.2));

    record Path(List<String> words, double logProb) {}

    static Path search(int width, int steps) {
        List<Path> beam = List.of(new Path(List.of("I"), 0.0));
        for (int s = 0; s < steps; s++) {
            List<Path> all = new ArrayList<>();
            for (Path p : beam) {
                String last = p.words().get(p.words().size() - 1);
                for (var e : NEXT.get(last).entrySet()) {
                    List<String> words = new ArrayList<>(p.words());
                    words.add(e.getKey());
                    double lp = p.logProb() + Math.log(e.getValue());
                    all.add(new Path(words, lp));
                }
            }
            all.sort((a, b) -> Double.compare(b.logProb(), a.logProb()));
            beam = all.subList(0, Math.min(width, all.size()));
        }
        return beam.get(0);
    }

    public static void main(String[] args) {
        for (int width : new int[] {1, 2, 3}) {
            Path p = search(width, 2);
            System.out.printf(Locale.US, "beam width %d: %-12s probability %.3f%n",
                width, String.join(" ", p.words()), Math.exp(p.logProb()));
        }
    }
}
