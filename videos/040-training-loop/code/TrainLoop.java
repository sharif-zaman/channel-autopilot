import java.util.*;

public class TrainLoop {
    static final String TEXT = "the cat sat on the mat. the cat ate the rat.";

    public static void main(String[] args) {
        List<Character> vocab = new ArrayList<>();
        for (char c : TEXT.toCharArray())
            if (!vocab.contains(c)) vocab.add(c);
        int v = vocab.size();
        int[] ids = new int[TEXT.length()];
        for (int i = 0; i < ids.length; i++)
            ids[i] = vocab.indexOf(TEXT.charAt(i));

        double[][] logits = new double[v][v];      // row = previous char
        double lr = 0.5;
        System.out.printf("chars: %d, guessing loss ln(%d) = %.3f%n",
            v, v, Math.log(v));

        for (int epoch = 0; epoch <= 400; epoch++) {
            double total = 0;
            double[][] grad = new double[v][v];
            for (int i = 0; i + 1 < ids.length; i++) {
                double[] z = logits[ids[i]];
                double max = Arrays.stream(z).max().getAsDouble(), sum = 0;
                double[] p = new double[v];
                for (int j = 0; j < v; j++) {
                    p[j] = Math.exp(z[j] - max);
                    sum += p[j];
                }
                for (int j = 0; j < v; j++) p[j] /= sum;
                total -= Math.log(p[ids[i + 1]]);
                for (int j = 0; j < v; j++)
                    grad[ids[i]][j] += p[j] - (j == ids[i + 1] ? 1 : 0);
            }
            int n = ids.length - 1;
            if (epoch == 0 || epoch == 10 || epoch == 100 || epoch == 400)
                System.out.printf("epoch %3d  loss %.3f%n", epoch, total / n);
            for (int r = 0; r < v; r++)
                for (int q = 0; q < v; q++)
                    logits[r][q] -= lr * grad[r][q] / n;
        }
        int c = vocab.indexOf('c'), t = vocab.indexOf('t');
        int a = vocab.indexOf('a');
        System.out.printf("after 'c': a=%.2f%n", softmaxAt(logits[c], a));
        System.out.printf("after 't': h=%.2f  ' '=%.2f  .=%.2f%n",
            softmaxAt(logits[t], vocab.indexOf('h')),
            softmaxAt(logits[t], vocab.indexOf(' ')),
            softmaxAt(logits[t], vocab.indexOf('.')));
    }

    static double softmaxAt(double[] z, int k) {
        double sum = 0;
        for (double x : z) sum += Math.exp(x);
        return Math.exp(z[k]) / sum;
    }
}
