import java.util.*;

public class ChunkSize {
    static final String[] NAMES = {"Orion", "Atlas", "Nova", "Helix", "Pulse", "Quartz",
        "Ember", "Delta", "Vertex", "Cobalt", "Lumen", "Zenith"};
    static final String[] FILLER = {
        "Logs are rotated every night at midnight.",
        "The team reviews dashboards each Monday morning.",
        "Deploys are announced in the engineering channel.",
        "Errors are grouped by their stack trace.",
        "Old reports are archived after one year.",
        "Alerts page the on call engineer first.",
        "Metrics are sampled every ten seconds.",
        "New hires receive access on their first day."};

    static Map<String, Integer> bag(String text) {
        Map<String, Integer> v = new HashMap<>();
        for (String w : text.toLowerCase().split("[^a-z0-9]+")) {
            if (!w.isEmpty()) v.merge(w, 1, Integer::sum);
        }
        return v;
    }

    static double cosine(Map<String, Integer> a, Map<String, Integer> b) {
        double dot = 0, na = 0, nb = 0;
        for (var e : a.entrySet()) dot += e.getValue() * b.getOrDefault(e.getKey(), 0);
        for (int x : a.values()) na += x * x;
        for (int x : b.values()) nb += x * x;
        return dot / Math.sqrt(na * nb);
    }

    public static void main(String[] args) {
        Random rnd = new Random(11);
        StringBuilder doc = new StringBuilder();
        for (int i = 0; i < NAMES.length; i++) {
            doc.append("The ").append(NAMES[i]).append(" service handles requests. ");
            doc.append("Its retry limit is ").append(i + 3).append(". ");
            for (int k = 0; k < 4; k++) doc.append(FILLER[rnd.nextInt(FILLER.length)]).append(' ');
        }
        String[] words = doc.toString().trim().split("\\s+");

        for (int[] cfg : new int[][] {{10, 10}, {30, 30}, {90, 90}, {250, 250}, {60, 30}}) {
            int size = cfg[0], step = cfg[1];
            List<String> chunks = new ArrayList<>();
            for (int i = 0; i < words.length; i += step) {
                int end = Math.min(words.length, i + size);
                chunks.add(String.join(" ", Arrays.copyOfRange(words, i, end)));
            }
            int correct = 0, wordsSent = 0;
            for (int i = 0; i < NAMES.length; i++) {
                var q = bag("What is the retry limit of the " + NAMES[i] + " service");
                String best = chunks.get(0);
                double bestSim = -1;
                for (String c : chunks) {
                    double sim = cosine(q, bag(c));
                    if (sim > bestSim) { bestSim = sim; best = c; }
                }
                wordsSent += best.split("\\s+").length;
                String answer = "The " + NAMES[i] + " service handles requests. "
                    + "Its retry limit is " + (i + 3) + ".";
                if (best.contains(answer)) correct++;
            }
            System.out.printf("size %3d step %3d: %2d chunks, found %2d of %d, %3d words sent%n",
                size, step, chunks.size(), correct, NAMES.length, wordsSent / NAMES.length);
        }
    }
}
