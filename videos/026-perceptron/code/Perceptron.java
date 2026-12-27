public class Perceptron {
    static final int[][] INPUTS = {{0, 0}, {0, 1}, {1, 0}, {1, 1}};

    static int predict(double[] w, int[] x) {
        return w[0] * x[0] + w[1] * x[1] + w[2] > 0 ? 1 : 0;
    }

    static void train(String name, int[] target) {
        double[] w = new double[3];
        int best = 0, firstPerfect = -1;
        for (int epoch = 1; epoch <= 1000; epoch++) {
            for (int i = 0; i < 4; i++) {
                int error = target[i] - predict(w, INPUTS[i]);
                w[0] += error * INPUTS[i][0];
                w[1] += error * INPUTS[i][1];
                w[2] += error;
            }
            int correct = 0;
            for (int i = 0; i < 4; i++) {
                if (predict(w, INPUTS[i]) == target[i]) correct++;
            }
            best = Math.max(best, correct);
            if (correct == 4 && firstPerfect < 0) firstPerfect = epoch;
        }
        if (firstPerfect > 0) {
            System.out.println(name + ": all 4 right after "
                + firstPerfect + " epochs");
        } else {
            System.out.println(name + ": never all 4 right in 1000 epochs"
                + " (best " + best + " of 4)");
        }
    }

    public static void main(String[] args) {
        train("AND", new int[] {0, 0, 0, 1});
        train("OR ", new int[] {0, 1, 1, 1});
        train("XOR", new int[] {0, 1, 1, 0});
    }
}
