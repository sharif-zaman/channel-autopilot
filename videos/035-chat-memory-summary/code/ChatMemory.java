import java.util.*;

public class ChatMemory {
    private final int budget;
    private final int keepLast;
    private String summary = "";
    private final List<String> recent = new ArrayList<>();

    ChatMemory(int budget, int keepLast) {
        this.budget = budget;
        this.keepLast = keepLast;
    }

    static int tokens(String s) {
        return s.isBlank() ? 0 : s.trim().split("\\s+").length;
    }

    int size() {
        int n = tokens(summary);
        for (String m : recent) n += tokens(m);
        return n;
    }

    // Stand-in for a model call: keeps the first 4 words of each message.
    static String summarize(String old, List<String> msgs) {
        StringBuilder sb = new StringBuilder(old);
        for (String m : msgs) {
            String[] w = m.split("\\s+");
            sb.append(' ').append(String.join(" ",
                Arrays.copyOf(w, Math.min(4, w.length)))).append(';');
        }
        return sb.toString().trim();
    }

    void add(String msg) {
        recent.add(msg);
        while (size() > budget && recent.size() > keepLast) {
            List<String> old = new ArrayList<>(recent.subList(0, 1));
            recent.remove(0);
            summary = summarize(summary, old);
        }
    }

    public static void main(String[] args) {
        ChatMemory mem = new ChatMemory(40, 2);
        String[] chat = {
            "user: My name is Sharif and I write Java for banks daily",
            "bot: Nice to meet you Sharif, how can I help with Java today",
            "user: I want to learn how retrieval augmented generation works",
            "bot: It fetches relevant text, then asks the model to answer",
            "user: Show me a tiny example with chunks and cosine similarity",
            "bot: Split the text into chunks, embed each one, rank by cosine",
            "user: Which chunk size should I start with for my documents",
            "bot: Start near 200 words with a little overlap and measure"
        };
        int all = 0;
        for (int i = 0; i < chat.length; i++) {
            all += tokens(chat[i]);
            mem.add(chat[i]);
            System.out.printf("msg %d: full history %d words, kept %d%n",
                i + 1, all, mem.size());
        }
        System.out.println("summary: " + mem.summary);
        System.out.println("recent kept: " + mem.recent.size() + " messages");
    }
}
