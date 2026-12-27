public class GradientDescent {
    static final double[] X = {0, 1, 2, 3, 4};
    static final double[] Y = {1, 3, 5, 7, 9};   // y = 2x + 1

    static double loss(double w, double b) {
        double s = 0;
        for (int i = 0; i < X.length; i++) {
            double e = w * X[i] + b - Y[i];
            s += e * e;
        }
        return s / X.length;
    }

    static void train(double lr, int steps) {
        double w = 0, b = 0;
        for (int step = 1; step <= steps; step++) {
            double gw = 0, gb = 0;
            for (int i = 0; i < X.length; i++) {
                double e = w * X[i] + b - Y[i];
                gw += 2 * e * X[i] / X.length;
                gb += 2 * e / X.length;
            }
            w -= lr * gw;
            b -= lr * gb;
        }
        System.out.printf("lr %.2f after %d steps: w=%.4g b=%.4g loss=%.3g%n",
            lr, steps, w, b, loss(w, b));
    }

    public static void main(String[] args) {
        System.out.println("target: w=2.000 b=1.000");
        train(0.01, 100);
        train(0.05, 100);
        train(0.20, 100);
    }
}
