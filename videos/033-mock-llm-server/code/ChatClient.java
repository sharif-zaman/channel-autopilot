import java.net.URI;
import java.net.http.*;

public class ChatClient {
    private final HttpClient http = HttpClient.newHttpClient();
    private final String url;

    ChatClient(String url) {
        this.url = url;
    }

    String ask(String prompt) throws Exception {
        for (int attempt = 1; attempt <= 3; attempt++) {
            HttpRequest request = HttpRequest.newBuilder(URI.create(url))
                .POST(HttpRequest.BodyPublishers.ofString(prompt)).build();
            HttpResponse<String> reply =
                http.send(request, HttpResponse.BodyHandlers.ofString());
            int status = reply.statusCode();
            if (status == 200) return reply.body().split("\"")[3];
            System.out.println("attempt " + attempt + " -> HTTP " + status);
        }
        throw new IllegalStateException("gave up after 3 attempts");
    }
}
