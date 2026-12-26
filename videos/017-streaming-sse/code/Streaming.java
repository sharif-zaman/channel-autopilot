import java.util.*;
import java.util.regex.*;

public class Streaming {
    public static void main(String[] args) {
        String stream = "data: {\"token\":\"Stream\"}\n\n"
            + "data: {\"token\":\"ing\"}\n\n"
            + "data: {\"token\":\" is\"}\n\n"
            + "data: {\"token\":\" just\"}\n\n"
            + "data: {\"token\":\" text\"}\n\n"
            + "data: [DONE]\n\n";

        Pattern tokenField = Pattern.compile("\"token\":\"([^\"]*)\"");
        StringBuilder buffer = new StringBuilder();
        StringBuilder answer = new StringBuilder();
        int chunks = 0, events = 0;

        for (int i = 0; i < stream.length(); i += 17) {
            buffer.append(stream, i, Math.min(stream.length(), i + 17));
            chunks++;
            int end;
            while ((end = buffer.indexOf("\n\n")) >= 0) {
                String event = buffer.substring(0, end);
                buffer.delete(0, end + 2);
                events++;
                if (event.equals("data: [DONE]")) continue;
                Matcher m = tokenField.matcher(event);
                if (m.find()) {
                    answer.append(m.group(1));
                    System.out.println("token: " + m.group(1));
                }
            }
        }
        System.out.println("answer: " + answer);
        System.out.println("network chunks: " + chunks + ", events: " + events);
    }
}
