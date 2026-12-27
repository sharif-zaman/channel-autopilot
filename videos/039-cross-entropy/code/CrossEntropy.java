public class CrossEntropy {
    static double[] softmax(double[] z) {
        double max = Math.max(z[0], Math.max(z[1], z[2]));
        double[] p = new double[z.length];
        double sum = 0;
        for (int i = 0; i < z.length; i++) {
            p[i] = Math.exp(z[i] - max);
            sum += p[i];
        }
        for (int i = 0; i < z.length; i++) p[i] /= sum;
        return p;
    }

    public static void main(String[] args) {
        System.out.println("probability given to the right answer:");
        double[] ps = {0.90, 0.50, 0.10, 0.01};
        for (double p : ps) {
            double ce = -Math.log(p);
            double sq = (1 - p) * (1 - p);
            System.out.printf("p=%.2f  cross-entropy %.3f  squared %.3f%n",
                p, ce, sq);
        }
        double[] logits = {2.0, 1.0, -1.0};
        double[] p = softmax(logits);
        System.out.printf("softmax: %.3f %.3f %.3f%n", p[0], p[1], p[2]);
        for (int truth = 0; truth < 3; truth++) {
            System.out.printf("answer %d: loss %.3f, gradient %.3f %.3f %.3f%n",
                truth, -Math.log(p[truth]),
                p[0] - (truth == 0 ? 1 : 0),
                p[1] - (truth == 1 ? 1 : 0),
                p[2] - (truth == 2 ? 1 : 0));
        }
    }
}
