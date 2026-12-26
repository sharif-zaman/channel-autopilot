import java.util.*;

public class LshSearch {
    static final int DIM = 64, BITS = 10, TABLES = 8;

    static double dot(float[] a, float[] b) {
        double s = 0;
        for (int i = 0; i < a.length; i++) s += a[i] * b[i];
        return s;
    }

    static double cosine(float[] a, float[] b) {
        return dot(a, b) / Math.sqrt(dot(a, a) * dot(b, b));
    }

    static int hash(float[] v, float[][] planes) {
        int h = 0;
        for (int b = 0; b < BITS; b++) {
            if (dot(v, planes[b]) > 0) h |= 1 << b;
        }
        return h;
    }

    public static void main(String[] args) {
        Random rnd = new Random(7);
        int n = 20000, queries = 200;
        float[][] data = new float[n][DIM];
        for (float[] v : data) {
            for (int i = 0; i < DIM; i++) v[i] = (float) rnd.nextGaussian();
        }

        float[][][] planes = new float[TABLES][BITS][DIM];
        List<Map<Integer, List<Integer>>> tables = new ArrayList<>();
        for (int t = 0; t < TABLES; t++) {
            for (float[] p : planes[t]) {
                for (int i = 0; i < DIM; i++) p[i] = (float) rnd.nextGaussian();
            }
            Map<Integer, List<Integer>> table = new HashMap<>();
            for (int id = 0; id < n; id++) {
                int h = hash(data[id], planes[t]);
                table.computeIfAbsent(h, k -> new ArrayList<>()).add(id);
            }
            tables.add(table);
        }

        int found = 0;
        long compared = 0;
        for (int q = 0; q < queries; q++) {
            int target = rnd.nextInt(n);
            float[] query = new float[DIM];
            for (int i = 0; i < DIM; i++) {
                query[i] = data[target][i] + (float) rnd.nextGaussian() * 0.5f;
            }

            int exact = -1;
            double bestScore = -1e9;
            for (int id = 0; id < n; id++) {
                double s = cosine(query, data[id]);
                if (s > bestScore) { bestScore = s; exact = id; }
            }

            Set<Integer> candidates = new HashSet<>();
            for (int t = 0; t < TABLES; t++) {
                int h = hash(query, planes[t]);
                candidates.addAll(tables.get(t).getOrDefault(h, List.of()));
            }
            int approx = -1;
            bestScore = -1e9;
            for (int id : candidates) {
                double s = cosine(query, data[id]);
                if (s > bestScore) { bestScore = s; approx = id; }
            }
            compared += candidates.size();
            if (approx == exact) found++;
        }
        System.out.println("brute force compares " + n + " vectors per query");
        System.out.println("LSH compares " + compared / queries + " vectors per query on average");
        System.out.println("LSH found the exact best match for " + found + " of " + queries + " queries");
    }
}
