import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class McpDemo {

    static final String VERSION = "2025-11-25";

    static final String TOOL = "{\"name\":\"count_words\","
        + "\"description\":\"Count the words in a piece of text\","
        + "\"inputSchema\":{\"type\":\"object\","
        + "\"properties\":{\"text\":{\"type\":\"string\"}},"
        + "\"required\":[\"text\"]}}";

    // Toy parsing with regular expressions keeps the protocol visible.
    // A real server should use a JSON library.
    static String find(String json, String key) {
        Matcher m = Pattern.compile("\"" + key + "\"\\s*:\\s*\"([^\"]*)\"").matcher(json);
        return m.find() ? m.group(1) : null;
    }

    static String idOf(String json) {
        Matcher m = Pattern.compile("\"id\"\\s*:\\s*(\\d+)").matcher(json);
        return m.find() ? m.group(1) : null;
    }

    static String ok(String id, String result) {
        return "{\"jsonrpc\":\"2.0\",\"id\":" + id + ",\"result\":" + result + "}";
    }

    static String fail(String id, int code, String message) {
        return "{\"jsonrpc\":\"2.0\",\"id\":" + id + ",\"error\":{\"code\":" + code
            + ",\"message\":\"" + message + "\"}}";
    }

    // One JSON-RPC message per line in, one line out. Notifications get no reply.
    static String handle(String line) {
        String method = find(line, "method");
        String id = idOf(line);
        switch (method) {
            case "initialize":
                return ok(id, "{\"protocolVersion\":\"" + VERSION + "\","
                    + "\"capabilities\":{\"tools\":{}},"
                    + "\"serverInfo\":{\"name\":\"word-tools\",\"version\":\"0.1.0\"}}");
            case "notifications/initialized":
                return null;
            case "tools/list":
                return ok(id, "{\"tools\":[" + TOOL + "]}");
            case "tools/call":
                return call(id, line);
            default:
                return fail(id, -32601, "Method not found: " + method);
        }
    }

    // A tool result: text for the model, plus a flag saying whether it is an error.
    static String result(String id, String text, boolean isError) {
        return ok(id, "{\"content\":[{\"type\":\"text\",\"text\":\"" + text + "\"}],"
            + "\"isError\":" + isError + "}");
    }

    static String call(String id, String line) {
        String name = find(line, "name");
        if (!"count_words".equals(name)) {
            return fail(id, -32602, "Unknown tool: " + name);
        }
        String text = find(line, "text");
        if (text == null) {
            return result(id, "Missing argument: text", true);
        }
        int words = text.isBlank() ? 0 : text.trim().split("\\s+").length;
        return result(id, words + " words", false);
    }

    static void send(String label, String request) {
        System.out.println("client -> " + label);
        String response = handle(request);
        if (response == null) return;
        if (label.equals("tools/call count_words")) {
            System.out.println("server <- " + response);
        } else if (response.contains("\"error\"")) {
            System.out.println("server <- protocol error " + find(response, "message"));
        } else if (response.contains("\"isError\":true")) {
            System.out.println("server <- tool error: " + find(response, "text"));
        } else if (response.contains("tools\":[")) {
            System.out.println("server <- 1 tool: " + find(response, "name"));
        } else {
            System.out.println("server <- version " + find(response, "protocolVersion"));
        }
    }

    public static void main(String[] args) {
        send("initialize", "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"initialize\",\"params\":{\"protocolVersion\":\"" + VERSION + "\"}}");
        send("notifications/initialized", "{\"jsonrpc\":\"2.0\",\"method\":\"notifications/initialized\"}");
        send("tools/list", "{\"jsonrpc\":\"2.0\",\"id\":2,\"method\":\"tools/list\"}");
        send("tools/call count_words", "{\"jsonrpc\":\"2.0\",\"id\":3,\"method\":\"tools/call\",\"params\":{\"name\":\"count_words\",\"arguments\":{\"text\":\"the quick brown fox\"}}}");
        send("tools/call count_words (no text)", "{\"jsonrpc\":\"2.0\",\"id\":4,\"method\":\"tools/call\",\"params\":{\"name\":\"count_words\",\"arguments\":{}}}");
        send("tools/call delete_everything", "{\"jsonrpc\":\"2.0\",\"id\":5,\"method\":\"tools/call\",\"params\":{\"name\":\"delete_everything\",\"arguments\":{}}}");
    }
}
