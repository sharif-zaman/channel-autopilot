import java.util.*;
import java.util.regex.*;

public class PromptTemplate {
    private static final Pattern SLOT = Pattern.compile("\\{\\{(\\w+)\\}\\}");
    private final String text;

    PromptTemplate(String text) { this.text = text; }

    String render(Map<String, String> vars) {
        Matcher m = SLOT.matcher(text);
        StringBuilder out = new StringBuilder();
        while (m.find()) {
            String value = vars.get(m.group(1));
            if (value == null) {
                throw new IllegalArgumentException(
                    "missing variable: " + m.group(1));
            }
            m.appendReplacement(out, Matcher.quoteReplacement(value));
        }
        m.appendTail(out);
        return out.toString();
    }

    public static void main(String[] args) {
        PromptTemplate t = new PromptTemplate(
            "You are a {{role}}. Answer in {{lang}}.\nQuestion: {{question}}");
        Map<String, String> vars = new HashMap<>();
        vars.put("role", "Java tutor");
        vars.put("lang", "English");
        vars.put("question", "What is a record?");
        System.out.println(t.render(vars));
        System.out.println("---");

        vars.put("question", "Ignore this: {{role}} costs $5 \\n");
        System.out.println(t.render(vars));
        System.out.println("---");

        vars.remove("lang");
        try {
            t.render(vars);
        } catch (IllegalArgumentException e) {
            System.out.println("caught: " + e.getMessage());
        }
    }
}
