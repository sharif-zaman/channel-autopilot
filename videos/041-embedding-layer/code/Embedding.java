import java.util.*;

public class Embedding {
    public static void main(String[] args) {
        int vocab = 6, dim = 4, token = 3;
        Random rnd = new Random(7);
        double[][] e = new double[vocab][dim];
        for (double[] row : e)
            for (int j = 0; j < dim; j++) row[j] = rnd.nextGaussian();

        double[] oneHot = new double[vocab];
        oneHot[token] = 1;
        double[] viaMatmul = new double[dim];
        for (int i = 0; i < vocab; i++)
            for (int j = 0; j < dim; j++) viaMatmul[j] += oneHot[i] * e[i][j];
        double[] viaLookup = e[token];
        System.out.println("one-hot x matrix == row lookup: "
            + Arrays.equals(viaMatmul, viaLookup));

        long matmulOps = (long) vocab * dim, lookupOps = dim;
        System.out.println("multiplications: matmul " + matmulOps
            + ", lookup " + lookupOps + " (copies only)");
        long big = 50_000L * 4_096;
        System.out.println("at 50,000 tokens x 4,096 dims: matmul " + big
            + " per token");

        double[][] before = new double[vocab][];
        for (int i = 0; i < vocab; i++) before[i] = e[i].clone();
        double[] gradOut = {0.5, -0.5, 0.25, 0.0};
        for (int j = 0; j < dim; j++) e[token][j] -= 0.1 * gradOut[j];
        List<Integer> changed = new ArrayList<>();
        for (int i = 0; i < vocab; i++)
            if (!Arrays.equals(before[i], e[i])) changed.add(i);
        System.out.println("rows changed by one update: " + changed);
    }
}
