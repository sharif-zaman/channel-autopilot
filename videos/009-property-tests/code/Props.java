import java.util.*;
import java.util.function.*;

public class Props {
    // Code under test: should return the list sorted with duplicates removed. It has a bug.
    static List<Integer> sortUnique(List<Integer> in) {
        List<Integer> out = new ArrayList<>();
        List<Integer> sorted = new ArrayList<>(in);
        Collections.sort(sorted);
        for (int i = 0; i < sorted.size(); i++) {
            if (i == 0 || sorted.get(i) - sorted.get(i - 1) > 0) out.add(sorted.get(i));
        }
        return out;
    }

    static boolean property(List<Integer> in) {
        List<Integer> out = sortUnique(in);
        if (new HashSet<>(out).size() != out.size()) return false;
        if (!new HashSet<>(in).equals(new HashSet<>(out))) return false;
        for (int i = 1; i < out.size(); i++) if (out.get(i) <= out.get(i - 1)) return false;
        return true;
    }

    static List<Integer> shrink(List<Integer> failing) {
        List<Integer> cur = failing;
        boolean progress = true;
        while (progress) {
            progress = false;
            for (int i = 0; i < cur.size(); i++) {
                List<Integer> smaller = new ArrayList<>(cur);
                smaller.remove(i);
                if (!property(smaller)) { cur = smaller; progress = true; break; }
            }
        }
        return cur;
    }

    public static void main(String[] args) {
        Random rnd = new Random(42);
        System.out.println("example test: " + (property(List.of(3, 1, 2, 1)) ? "pass" : "FAIL"));
        for (int run = 1; run <= 1000; run++) {
            List<Integer> in = new ArrayList<>();
            int n = rnd.nextInt(8);
            for (int i = 0; i < n; i++) in.add(rnd.nextInt());
            if (!property(in)) {
                System.out.println("failed on run " + run + " with " + in.size() + " numbers");
                System.out.println("shrunk to: " + shrink(in));
                return;
            }
        }
        System.out.println("all 1000 runs passed");
    }
}
