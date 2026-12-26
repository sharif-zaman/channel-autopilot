"""One-off: writes video.yaml for 013-015. After this, edit the yaml files directly."""
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from gen_scripts import H, FLOW, BARS, BUL, CODE, OUT, ST  # noqa

def N(text, sub, tone=None):
    d = {"text": text, "sub": sub}
    if tone:
        d["tone"] = tone
    return d

LLM = "LLM Internals in Java: Sampling, Embeddings, RAG"
AGENTS = "AI Agents and MCP in Java"

V = {}
V["013-attention"] = dict(
    id="013-attention", title="Attention From Scratch in Java (What Makes LLMs Work)",
    description=("Attention is how a language model decides which earlier words matter for the word it is working on. "
                 "This video computes attention for three words in plain Java: scores, softmax, and a weighted mix.\n\n"
                 "The vectors are small hand-made numbers, not learned by a real model, so only the method is real.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/013-attention."),
    tags=["attention", "transformer", "LLM", "softmax", "Java", "AI explained"], category_id="28", playlist=LLM,
    thumbnail_text="*ATTENTION* IN 40 LINES", thumbnail_sub="Built from scratch in Java", main_class="Attention",
    expect=["cat  score 1.04  weight 0.56", "output: [0.56, 0.26]"],
    scenes=[
        H("This is the one idea behind *every modern LLM*. We can build it in *forty lines* of Java.",
          "This is the one idea behind every modern language model, and we can build it in about forty lines of Java. It is called attention.",
          "Attention from scratch"),
        FLOW("Attention for one word", [N("Query", "what am I looking for?"), N("Keys", "what does each word offer?"),
             N("Scores", "query dot key"), N("Softmax", "scores become weights"), N("Mix values", "weighted sum")],
             "Here is the idea. The word we are working on makes a query, like a question. Every earlier word has a key, which says what it offers. We score each key against the query. Softmax turns the scores into weights that add up to one. And the output is a mix of the words' values, using those weights."),
        CODE("Attention.java", [10, 20], "Softmax: scores to weights", [[10, 13], [14, 17], [18, 19]],
             "Softmax first. We subtract the largest score so the exponentials stay small and safe. Then we take the exponential of each score. And finally we divide by the total, so everything adds up to one."),
        CODE("Attention.java", [26, 37], "Score, softmax, mix", [[26, 26], [28, 32], [34, 37]],
             "Now the main part. The query is a small list of numbers. For each word, the score is the dot product of the query and that word's key, divided by the square root of the vector size, which keeps the numbers from growing. Softmax turns scores into weights. Then the output is each word's value, multiplied by its weight, and added up."),
        BARS("How much attention each word gets", [dict(caption="weights, add up to 1", items=[["the", 0.21], ["cat", 0.56], ["sat", 0.23]])],
             "Here are the weights. The word cat gets fifty six percent of the attention, because its key matches the query best. The other two words share the rest.",
             max=1, fmt="{:.2f}", tones=["warn", "good", "warn"]),
        OUT("Real output from this run",
            "And here is the real output. Cat scored one point oh four, and got a weight of point five six. The mixed output is point five six, point two six, which is mostly the value of cat. The numbers here were made by hand, so a real model learns them instead. But the method is exactly this."),
        ST("Why it matters", "Each word looks back and picks what matters.",
           "So attention lets each word look back at the other words and pick what matters. A real model does this for every word, with many sets of queries, keys and values at once, and stacks it many layers deep."),
        ST("Takeaway", "Scores, softmax, weighted mix.",
           "That is attention. Scores, softmax, weighted mix. Next, we look at something that limits all of this, the context window, and how to treat it as a budget."),
    ])
V["014-context-budget"] = dict(
    id="014-context-budget", title="Your LLM Context Window Is a Budget (Java Demo)",
    description=("Every model has a limit on how much text it can read at once. This video builds a small context budget in Java: "
                 "reserve room for the answer, then keep as much recent chat history as fits.\n\n"
                 "Token counts here are a rough estimate (about 1.3 per word), not a real tokenizer.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/014-context-budget."),
    tags=["context window", "tokens", "LLM", "chatbot", "Java", "AI explained"], category_id="28", playlist=LLM,
    thumbnail_text="*CONTEXT* WINDOW = BUDGET", thumbnail_sub="Trim chat history in Java", main_class="ContextBudget",
    expect=["history budget: 48 tokens", "kept 3 of 6 messages (43 tokens)"],
    scenes=[
        H("Your chatbot *forgets* the start of the conversation. Here is *why*, and how to choose what it forgets.",
          "Your chatbot forgets the start of the conversation. Here is why, and how to choose what it forgets, in Java.",
          "The context window"),
        FLOW("Where the window goes", [N("System prompt", "always included"), N("Answer reserve", "room for the reply", "warn"),
             N("History", "newest first"), N("Dropped", "oldest messages", "bad")],
             "A model can only read so much text at once. That limit is the context window, and it is shared. The system prompt takes some. You must reserve room for the answer, or it gets cut off. Whatever is left is for the chat history, and we fill it from the newest message backwards. Anything that does not fit is dropped."),
        BUL("Counting tokens", ["Models count tokens, not words", "A token is a piece of a word", "Here: words times 1.3, a rough guess", "Real code uses the model's tokenizer"],
            "First, we need to count. Models count tokens, which are pieces of words. In this demo we guess by multiplying the word count by one point three. That is only an estimate. Real code should use the tokenizer of the model it calls."),
        CODE("ContextBudget.java", [20, 28], "Newest first, until it is full", [[20, 22], [23, 25], [26, 28]],
             "Here is the core. The budget is the window, minus the answer reserve, minus the system prompt. Then we walk the history from the newest message to the oldest. If the next message does not fit, we stop. Otherwise we keep it, and add its cost."),
        BARS("A 100 token window", [dict(caption="tokens", items=[["system", 12], ["answer reserve", 40], ["history kept", 43], ["free", 5]])],
             "Here is how our hundred token window is spent. Twelve tokens for the system prompt, forty reserved for the answer, forty three for the history we kept, and five left over.",
             max=100, fmt="{:.0f}", tones=["warn", "warn", "good", "good"]),
        OUT("Real output from this run",
            "And the output. The history budget is forty eight tokens. Of six messages, three fit, using forty three tokens. The oldest one we kept is the answer about adding methods to a record. The first three messages are gone, so the model no longer sees that the chat started with a question about records."),
        ST("Why it matters", "What you drop changes the answer.",
           "This matters because what you drop changes the answer. Dropping the oldest message is the simplest rule. Better rules summarize old messages, or always keep the first one. Either way, you are making a choice, so make it on purpose."),
        ST("Takeaway", "Treat the window as a budget.",
           "So treat the context window as a budget, and spend it on purpose. Next, what happens when the model's API is busy and says no. Retries with backoff."),
    ])
V["015-retry-backoff"] = dict(
    id="015-retry-backoff", title="Retries With Backoff and Jitter for LLM API Calls (Java)",
    description=("LLM APIs sometimes answer with rate limit errors. This video shows retries with exponential backoff and full jitter in Java, "
                 "using a simulated API that fails three times and then succeeds.\n\n"
                 "The API is simulated and the waits are only printed, not slept, so the demo runs instantly.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/015-retry-backoff."),
    tags=["retry", "exponential backoff", "jitter", "rate limit", "LLM API", "Java", "AI explained"], category_id="28", playlist=AGENTS,
    thumbnail_text="*429* TOO MANY REQUESTS", thumbnail_sub="Backoff and jitter in Java", main_class="Backoff",
    expect=["answer on call 4", "total wait: 1663 ms"],
    scenes=[
        H("The AI API just said *429*. If you *retry instantly*, you make it *worse*.",
          "The AI API just said four twenty nine, too many requests. If you retry instantly, you make it worse. Here is the standard fix, in Java.",
          "Retries done right"),
        FLOW("One retry loop", [N("Call the API", "may fail"), N("Failed?", "429 or 5xx", "warn"), N("Wait a random time", "up to a growing ceiling"), N("Try again", "up to a limit")],
             "Here is the loop. Call the API. If it fails with a rate limit or a server error, wait, and then try again, up to a limit. The important part is how long we wait. The ceiling doubles with each failure, which is exponential backoff. And the actual wait is a random number below that ceiling, which is called jitter.",
             loop=True, loop_label="stop after a few attempts"),
        CODE("Backoff.java", [18, 28], "Ceiling doubles, wait is random", [[18, 21], [22, 24], [25, 28]],
             "In code, the ceiling is the base, five hundred milliseconds, shifted left by the attempt number, so it doubles each time, with a cap. The wait is a random fraction of that ceiling. We add it up, and print it. In real code you would sleep here instead."),
        BARS("Wait ceiling and actual wait, in ms", [dict(caption="ceiling", items=[["try 1", 500], ["try 2", 1000], ["try 3", 2000]]),
             dict(caption="actual wait", items=[["try 1", 363], ["try 2", 683], ["try 3", 617]])],
             "Here are the three waits from our run. The ceilings are five hundred, one thousand, and two thousand milliseconds. The actual waits are random, and always below the ceiling. Three hundred sixty three, six hundred eighty three, and six hundred seventeen.",
             max=2000, fmt="{:,.0f}", tones=["warn", "good"]),
        OUT("Real output from this run",
            "And the real output. The first three calls fail. The fourth call works, after a total wait of sixteen hundred sixty three milliseconds. The API here is simulated, and we only printed the waits, so this ran instantly."),
        ST("Why jitter", "Without jitter, every client retries together.",
           "Why the randomness? Imagine a thousand clients that all failed at the same moment. Without jitter, they all wait the same time, and all retry together, and the server gets hit by the same wave again. Jitter spreads them out."),
        ST("Takeaway", "Back off, add jitter, and stop eventually.",
           "So back off, add jitter, and stop eventually. If the server sends a retry after header, follow it. Next, a way to avoid some calls altogether. A semantic cache."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
