import java.util.concurrent.*;

public class Breaker {
    enum State { CLOSED, OPEN, HALF_OPEN }

    private State state = State.CLOSED;
    private int failures = 0;
    private long openedAt = 0;
    private final int maxFailures;
    private final long cooldownMs;
    private final long timeoutMs;
    private final ExecutorService pool = Executors.newCachedThreadPool(r -> {
        Thread t = new Thread(r);
        t.setDaemon(true);
        return t;
    });

    Breaker(int maxFailures, long cooldownMs, long timeoutMs) {
        this.maxFailures = maxFailures;
        this.cooldownMs = cooldownMs;
        this.timeoutMs = timeoutMs;
    }

    String call(Callable<String> task) {
        if (state == State.OPEN) {
            if (System.currentTimeMillis() - openedAt < cooldownMs) {
                return "REJECTED (circuit open, no call made)";
            }
            state = State.HALF_OPEN;
        }
        Future<String> f = pool.submit(task);
        try {
            String result = f.get(timeoutMs, TimeUnit.MILLISECONDS);
            failures = 0;
            state = State.CLOSED;
            return "ok: " + result;
        } catch (Exception e) {
            f.cancel(true);
            failures++;
            if (state == State.HALF_OPEN || failures >= maxFailures) {
                state = State.OPEN;
                openedAt = System.currentTimeMillis();
            }
            return "FAILED (" + e.getClass().getSimpleName() + ")";
        }
    }

    public static void main(String[] args) throws Exception {
        Breaker b = new Breaker(3, 300, 100);
        Callable<String> slow = () -> { Thread.sleep(500); return "late"; };
        Callable<String> fast = () -> "Paris";
        for (int i = 1; i <= 5; i++) {
            String r = b.call(slow);
            System.out.println("call " + i + ": " + r + " -> " + b.state);
        }
        Thread.sleep(350);
        for (int i = 6; i <= 7; i++) {
            String r = b.call(fast);
            System.out.println("call " + i + ": " + r + " -> " + b.state);
        }
    }
}
