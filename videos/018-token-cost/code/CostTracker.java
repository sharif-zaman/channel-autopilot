import java.util.*;

public class CostTracker {
    public static void main(String[] args) {
        long inputPerMillion = 3_000_000;
        long outputPerMillion = 15_000_000;
        long budget = 50_000;
        long spent = 0;

        int[][] requests = {{1200, 300}, {4000, 800}, {900, 150}, {6000, 1500}, {2500, 600}};
        for (int i = 0; i < requests.length; i++) {
            long in = requests[i][0], out = requests[i][1];
            long cost = (in * inputPerMillion + out * outputPerMillion) / 1_000_000;
            if (spent + cost > budget) {
                System.out.println("request " + (i + 1) + ": BLOCKED, would cost "
                    + cost + " and only " + (budget - spent) + " is left");
                continue;
            }
            spent += cost;
            System.out.println("request " + (i + 1) + ": cost " + cost + ", total " + spent);
        }
        System.out.printf(Locale.US, "spent $%.4f of $%.4f%n", spent / 1_000_000.0, budget / 1_000_000.0);
    }
}
