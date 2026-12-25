import java.util.Arrays;
import java.util.Random;

public class VectorSearch {

    // Cosine similarity: 1.0 means the same direction, 0 means unrelated.
    static double cosine(float[] a, int aOff, float[] b, int bOff, int dim) {
        double dot = 0, na = 0, nb = 0;
        for (int i = 0; i < dim; i++) {
            float x = a[aOff + i], y = b[bOff + i];
            dot += x * y;
            na += x * x;
            nb += y * y;
        }
        return dot / (Math.sqrt(na) * Math.sqrt(nb));
    }

    // Score every stored vector against the query and keep the best k.
    static int[] topK(float[] store, int count, int dim, float[] query, int k) {
        double[] scores = new double[count];
        Integer[] order = new Integer[count];
        for (int i = 0; i < count; i++) {
            scores[i] = cosine(store, i * dim, query, 0, dim);
            order[i] = i;
        }
        Arrays.sort(order, (x, y) -> Double.compare(scores[y], scores[x]));
        int[] best = new int[k];
        for (int i = 0; i < k; i++) best[i] = order[i];
        return best;
    }

    static float[] randomStore(int count, int dim, long seed) {
        Random rng = new Random(seed);
        float[] store = new float[count * dim];
        for (int i = 0; i < store.length; i++) store[i] = (float) rng.nextGaussian();
        return store;
    }

    public static void main(String[] args) {
        // Part 1: made-up 4-number vectors (animal, food, vehicle, royalty). Real ones come from a model.
        String[] words = {"dog", "pizza", "car", "king", "wolf", "truck"};
        float[] toy = {
            0.9f, 0.1f, 0.0f, 0.1f,
            0.0f, 0.9f, 0.0f, 0.0f,
            0.0f, 0.0f, 0.9f, 0.0f,
            0.1f, 0.0f, 0.0f, 0.9f,
            0.8f, 0.1f, 0.1f, 0.2f,
            0.0f, 0.0f, 0.8f, 0.1f};
        float[] puppy = {0.95f, 0.1f, 0.0f, 0.0f};
        System.out.println("query: puppy");
        for (int idx : topK(toy, words.length, 4, puppy, 3)) {
            System.out.printf(java.util.Locale.US, "  %-6s %.3f%n", words[idx], cosine(toy, idx * 4, puppy, 0, 4));
        }

        // Part 2: brute force over random 384-number vectors, timed.
        int dim = 384;
        float[] query = randomStore(1, dim, 7);
        for (int count : new int[] {1_000, 100_000}) {
            float[] store = randomStore(count, dim, 42);
            topK(store, count, dim, query, 5); // warm up
            long start = System.nanoTime();
            topK(store, count, dim, query, 5);
            long ms = (System.nanoTime() - start) / 1_000_000;
            System.out.printf(java.util.Locale.US, "%,d vectors: %,d multiply-adds, %d ms%n", count, (long) count * dim, ms);
        }
    }
}
