import java.util.*;

public class Backoff {
    static int calls = 0;

    static String flakyApi() {
        calls++;
        if (calls <= 3) throw new RuntimeException("429 Too Many Requests");
        return "answer on call " + calls;
    }

    public static void main(String[] args) {
        Random rnd = new Random(42);
        long baseMs = 500, capMs = 8000;
        int maxAttempts = 5;
        long totalWait = 0;

        for (int attempt = 0; attempt < maxAttempts; attempt++) {
            try {
                System.out.println(flakyApi());
                break;
            } catch (RuntimeException e) {
                long ceiling = Math.min(capMs, baseMs * (1L << attempt));
                long wait = (long) (rnd.nextDouble() * ceiling);
                totalWait += wait;
                System.out.println("attempt " + (attempt + 1) + " failed: " + e.getMessage()
                    + " -> wait " + wait + " ms (ceiling " + ceiling + ")");
            }
        }
        System.out.println("total wait: " + totalWait + " ms");
    }
}
