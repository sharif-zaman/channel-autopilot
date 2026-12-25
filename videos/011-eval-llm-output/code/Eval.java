import java.util.*;
import java.util.function.*;

public class Eval {
    record Case(String question, String mustContain) {}

    static final List<Case> CASES = List.of(
        new Case("Capital of France?", "Paris"),
        new Case("2 + 2?", "4"),
        new Case("Largest planet?", "Jupiter"),
        new Case("Chemical symbol for gold?", "Au"),
        new Case("Days in a leap year?", "366"));

    // Two scripted stand-ins for model versions, so the numbers are repeatable.
    static String modelV1(String q) {
        return switch (q) {
            case "Capital of France?" -> "The capital is Paris.";
            case "2 + 2?" -> "4";
            case "Largest planet?" -> "Saturn";
            case "Chemical symbol for gold?" -> "Au";
            default -> "I am not sure.";
        };
    }

    static String modelV2(String q) {
        return switch (q) {
            case "Capital of France?" -> "Paris";
            case "2 + 2?" -> "It equals 4";
            case "Largest planet?" -> "Jupiter";
            case "Days in a leap year?" -> "365";
            default -> "I am not sure.";
        };
    }

    static Set<String> run(String name, Function<String, String> model) {
        Set<String> passed = new TreeSet<>();
        for (Case c : CASES) {
            String answer = model.apply(c.question());
            if (answer.contains(c.mustContain())) passed.add(c.question());
        }
        System.out.println(name + ": " + passed.size() + " of " + CASES.size() + " passed");
        return passed;
    }

    public static void main(String[] args) {
        Set<String> v1 = run("v1", Eval::modelV1);
        Set<String> v2 = run("v2", Eval::modelV2);
        Set<String> regressions = new TreeSet<>(v1);
        regressions.removeAll(v2);
        System.out.println("regressions in v2: " + regressions);
    }
}
