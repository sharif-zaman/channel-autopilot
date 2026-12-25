import java.util.*;

public class AgentLoop {
    record Step(String tool, String arg, String answer) {}

    // A scripted stand-in for a real model: it picks the next step from the transcript.
    static Step toyModel(List<String> transcript) {
        String last = transcript.get(transcript.size() - 1);
        if (transcript.size() == 1) return new Step("lookup", "price of widget", null);
        if (last.startsWith("lookup:")) return new Step("calc", "12 * 3", null);
        if (last.startsWith("calc:")) {
            return new Step(null, null, "3 widgets cost " + last.substring(6).trim() + " dollars.");
        }
        return new Step(null, null, "I am stuck.");
    }

    static String callTool(String tool, String arg) {
        return switch (tool) {
            case "lookup" -> "12 dollars per widget";
            case "calc" -> {
                String[] p = arg.split(" \\* ");
                yield String.valueOf(Integer.parseInt(p[0]) * Integer.parseInt(p[1]));
            }
            default -> "unknown tool " + tool;
        };
    }

    public static void main(String[] args) {
        List<String> transcript = new ArrayList<>(List.of("user: What do 3 widgets cost?"));
        int maxSteps = 5;
        for (int i = 1; i <= maxSteps; i++) {
            Step s = toyModel(transcript);
            if (s.answer() != null) {
                System.out.println("step " + i + ": final answer -> " + s.answer());
                return;
            }
            String result = callTool(s.tool(), s.arg());
            System.out.println("step " + i + ": " + s.tool() + "(" + s.arg() + ") -> "
                + result);
            transcript.add(s.tool() + ": " + result);
        }
        System.out.println("stopped: step limit reached");
    }
}
