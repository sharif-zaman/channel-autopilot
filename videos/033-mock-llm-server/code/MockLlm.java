import com.sun.net.httpserver.HttpServer;
import java.net.InetSocketAddress;
import java.util.*;

public class MockLlm {
    public static void main(String[] args) throws Exception {
        Deque<Integer> script = new ArrayDeque<>(List.of(429, 200));
        List<String> seen = new ArrayList<>();

        InetSocketAddress local = new InetSocketAddress("127.0.0.1", 0);
        HttpServer server = HttpServer.create(local, 0);
        server.createContext("/v1/chat", exchange -> {
            seen.add(new String(exchange.getRequestBody().readAllBytes()));
            int status = script.poll();
            String body = status == 200
                ? "{\"content\":\"Paris\"}"
                : "{\"error\":\"slow down\"}";
            byte[] bytes = body.getBytes();
            exchange.sendResponseHeaders(status, bytes.length);
            exchange.getResponseBody().write(bytes);
            exchange.close();
        });
        server.start();

        int port = server.getAddress().getPort();
        String url = "http://127.0.0.1:" + port + "/v1/chat";
        String answer = new ChatClient(url).ask("What is the capital of France?");
        server.stop(0);

        System.out.println("answer: " + answer);
        System.out.println("mock server saw " + seen.size() + " requests");
        System.out.println("last prompt: " + seen.get(seen.size() - 1));
    }
}
