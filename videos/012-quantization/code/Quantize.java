import java.util.*;

public class Quantize {
    public static void main(String[] args) {
        Random rnd = new Random(7);
        int n = 4096;
        float[] weights = new float[n];
        float[] input = new float[n];
        for (int i = 0; i < n; i++) {
            weights[i] = (float) (rnd.nextGaussian() * 0.05);
            input[i] = (float) rnd.nextGaussian();
        }

        float maxAbs = 0;
        for (float w : weights) maxAbs = Math.max(maxAbs, Math.abs(w));
        float scale = maxAbs / 127f;

        byte[] q = new byte[n];
        for (int i = 0; i < n; i++) q[i] = (byte) Math.round(weights[i] / scale);

        double exact = 0, approx = 0, worstError = 0;
        for (int i = 0; i < n; i++) {
            exact += weights[i] * input[i];
            approx += (q[i] * scale) * input[i];
            worstError = Math.max(worstError, Math.abs(weights[i] - q[i] * scale));
        }

        System.out.println("float32 size: " + n * 4 + " bytes");
        System.out.println("int8 size:    " + n + " bytes (plus one scale)");
        System.out.printf(Locale.US, "worst weight error: %.5f (scale %.5f)%n", worstError, scale);
        System.out.printf(Locale.US, "dot product: exact %.4f, int8 %.4f%n", exact, approx);
    }
}
