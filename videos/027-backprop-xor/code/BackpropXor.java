import java.util.*;

public class BackpropXor {
    static double sigmoid(double x) {
        return 1 / (1 + Math.exp(-x));
    }

    static double unit(double[] w, double[] x) {
        return sigmoid(w[0] * x[0] + w[1] * x[1] + w[2]);
    }

    public static void main(String[] args) {
        double[][] in = {{0, 0}, {0, 1}, {1, 0}, {1, 1}};
        double[] target = {0, 1, 1, 0};
        int hidden = 3;
        Random rnd = new Random(1);
        double[][] w1 = new double[hidden][3];
        double[] w2 = new double[hidden + 1];
        for (double[] row : w1) {
            for (int j = 0; j < 3; j++) row[j] = rnd.nextGaussian();
        }
        for (int j = 0; j <= hidden; j++) w2[j] = rnd.nextGaussian();

        double rate = 0.5;
        for (int epoch = 0; epoch <= 10000; epoch++) {
            double loss = 0;
            for (int n = 0; n < 4; n++) {
                double[] h = new double[hidden];
                double sum = w2[hidden];
                for (int j = 0; j < hidden; j++) {
                    h[j] = unit(w1[j], in[n]);
                    sum += w2[j] * h[j];
                }
                double out = sigmoid(sum);
                double err = out - target[n];
                loss += err * err;
                double dOut = err * out * (1 - out);
                for (int j = 0; j < hidden; j++) {
                    double dHidden = dOut * w2[j] * h[j] * (1 - h[j]);
                    w2[j] -= rate * dOut * h[j];
                    w1[j][0] -= rate * dHidden * in[n][0];
                    w1[j][1] -= rate * dHidden * in[n][1];
                    w1[j][2] -= rate * dHidden;
                }
                w2[hidden] -= rate * dOut;
            }
            if (epoch == 0 || epoch == 1000 || epoch == 10000) {
                System.out.printf(Locale.US, "epoch %5d  loss %.4f%n",
                    epoch, loss);
            }
        }
        for (int n = 0; n < 4; n++) {
            double sum = w2[hidden];
            for (int j = 0; j < hidden; j++) {
                sum += w2[j] * unit(w1[j], in[n]);
            }
            double p = sigmoid(sum);
            System.out.printf(Locale.US, "%.0f xor %.0f -> %.2f%n",
                in[n][0], in[n][1], p);
        }
    }
}
