"""One-off: writes video.yaml for 016-018. After this, edit the yaml files directly."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent

def H(text, narration, sub=None): return dict(kind="hook", text=text, **({"sub": sub} if sub else {}), pad=0.3, narration=narration)
def FLOW(heading, nodes, narration, **kw): return dict(kind="flow", heading=heading, nodes=nodes, **kw, narration=narration)
def BARS(heading, series, narration, **kw): return dict(kind="bars", heading=heading, series=series, **kw, narration=narration)
def BUL(heading, items, narration): return dict(kind="bullets", heading=heading, items=items, narration=narration)
def CODE(file, lines, caption, steps, narration): return dict(kind="code", file=file, lines=lines, caption=caption, steps=steps, narration=narration)
def OUT(heading, narration): return dict(kind="output", heading=heading, narration=narration)
def ST(heading, text, narration): return dict(kind="statement", heading=heading, text=text, narration=narration)
def N(text, sub, tone=None):
    d = {"text": text, "sub": sub}
    if tone:
        d["tone"] = tone
    return d

LLM = "LLM Internals in Java: Sampling, Embeddings, RAG"
AGENTS = "AI Agents and MCP in Java"
V = {}
V["016-semantic-cache"] = dict(
    id="016-semantic-cache", title="Semantic Cache for LLM Answers: Skip Repeat API Calls (Java)",
    description=("A semantic cache reuses an earlier answer when a new question means nearly the same thing. This video builds one in Java: "
                 "turn each question into a vector, compare with cosine similarity, and only call the model on a miss.\n\n"
                 "The vectors here are simple word counts, not real embeddings, so it only matches questions that share words. "
                 "Real embeddings also match paraphrases.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/016-semantic-cache."),
    tags=["semantic cache", "LLM cost", "cosine similarity", "embeddings", "Java", "AI explained"], category_id="28", playlist=AGENTS,
    thumbnail_text="*CACHE* YOUR LLM ANSWERS", thumbnail_sub="Semantic cache in Java", main_class="SemanticCache",
    expect=["HIT  0.87  Reverse a Java string please", "model calls: 2 of 5"],
    scenes=[
        H("Five questions. *Two* model calls. The other *three* answers were *free*.",
          "Five questions came in. Only two of them needed the model. The other three answers were free. Here is how a semantic cache does that, in Java.",
          "Semantic cache"),
        FLOW("Check the cache first", [N("New question", "turn it into a vector"), N("Compare", "cosine similarity to saved ones"),
             N("Close enough?", "above a threshold", "warn"), N("Hit: reuse", "no model call", "good"), N("Miss: ask model", "then save the answer", "bad")],
             "Here is the idea. A new question comes in. We turn it into a vector, and compare it to the questions we saved before, using cosine similarity. If one is close enough, above a threshold, we reuse its answer, and skip the model. If not, we call the model, and save the new answer for next time."),
        CODE("SemanticCache.java", [16, 24], "Cosine similarity", [[16, 17], [18, 20], [21, 23]],
             "Cosine similarity first. We add up the products of matching words to get the dot product. Then we measure the length of each vector. And dividing one by the other gives a number from zero to one. One means the same direction, so the same words."),
        CODE("SemanticCache.java", [38, 51], "Best match above the threshold", [[38, 40], [41, 44], [45, 51]],
             "Now the lookup. We turn the question into a vector. We find the saved question with the highest similarity. If it is at least point eight, that is a hit, and we print it. Otherwise it is a miss. We count a model call, and save this question with its new answer."),
        OUT("Real output from this run",
            "And the real output. The first question is a miss, because the cache is empty. The same question in different words is a hit, with a similarity of one. What is a Java record is a miss, since it shares only one word. Reverse a Java string, please, is a hit at point eight seven. And the last one is a hit. Two model calls for five questions."),
        BUL("What this toy cannot do", ["It counts words, not meaning", "A paraphrase with new words would miss", "Real embeddings catch those", "Pick the threshold with real data"],
            "Now the honest part. This toy counts words, not meaning. A question that says the same thing with different words would be a miss. Real embeddings fix that, because similar meanings get similar vectors. And the threshold matters. Too low, and you return the wrong answer. Too high, and you never hit. Test it on your own questions."),
        ST("Takeaway", "Same question, same answer, no new bill.",
           "So a semantic cache means the same question gets the same answer, without a new bill. Next, how streaming works, so that answers appear word by word."),
    ])
V["017-streaming-sse"] = dict(
    id="017-streaming-sse", title="How LLM Streaming Works: Server-Sent Events in Java",
    description=("Chat apps show an answer word by word because the API streams it as server-sent events. This video parses a simulated stream in Java, "
                 "including the tricky part: network chunks do not line up with events.\n\n"
                 "The stream is a hard-coded string, not a real API call.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/017-streaming-sse."),
    tags=["streaming", "server-sent events", "SSE", "LLM API", "Java", "AI explained"], category_id="28", playlist=LLM,
    thumbnail_text="*STREAMING* IS JUST TEXT", thumbnail_sub="Server-sent events in Java", main_class="Streaming",
    expect=["answer: Streaming is just text", "network chunks: 8, events: 6"],
    scenes=[
        H("Why does the AI answer *word by word*? Because the reply is *a stream of tiny text events*.",
          "Why does the AI type its answer word by word? Because the reply arrives as a stream of tiny text events. Let us parse one in Java.",
          "LLM streaming"),
        FLOW("What the server sends", [N("data: {token}", "one event per piece"), N("Blank line", "ends the event"), N("data: {token}", "next event"), N("data: [DONE]", "the end marker", "good")],
             "The format is called server-sent events. It is plain text. Each event is a line that starts with data, then a blank line. The data holds one small piece of the answer. And a special data line, DONE, says the stream has ended."),
        CODE("Streaming.java", [16, 25], "Read chunks into a buffer", [[18, 20], [21, 25]],
             "Here is the catch. The network does not deliver one event at a time. It delivers chunks, and a chunk can end in the middle of an event. So we append each chunk to a buffer. Then, while the buffer holds a blank line, we cut off one complete event, and handle it."),
        CODE("Streaming.java", [26, 32], "Pull out the token", [[26, 27], [28, 31]],
             "To handle an event, if it is the DONE marker, we skip it. Otherwise, a regular expression finds the token field. We add it to the answer, and print it. In a chat app, this is the moment the word appears on the screen."),
        OUT("Real output from this run",
            "And the real output. Five tokens arrive, one by one. Together they spell, streaming is just text. The stream came in eight network chunks, but held six events. They did not line up, and the buffer handled it."),
        ST("Why it matters", "Users see the first words in a moment.",
           "Why stream at all? Because the total time to finish an answer does not change, but the user sees the first words almost at once. That makes the app feel much faster."),
        ST("Takeaway", "Buffer the chunks, split on blank lines.",
           "So buffer the chunks, and split on blank lines. The same idea works for any streaming API. Next, how to keep your bill under control. A token cost tracker."),
    ])
V["018-token-cost"] = dict(
    id="018-token-cost", title="Track LLM Token Costs and Set a Budget Limit in Java",
    description=("LLM APIs charge per token, and output tokens usually cost more than input tokens. This video tracks the cost of each request in Java "
                 "and blocks any request that would go over a budget.\n\n"
                 "The prices are made-up example prices, not any real model's. Costs are counted in millionths of a dollar to avoid rounding errors.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/018-token-cost."),
    tags=["token cost", "LLM pricing", "budget", "LLM API", "Java", "AI explained"], category_id="28", playlist=AGENTS,
    thumbnail_text="STOP *OVERSPENDING* ON LLMS", thumbnail_sub="Token cost tracker in Java", main_class="CostTracker",
    expect=["request 4: BLOCKED, would cost 40500 and only 12950 is left", "spent $0.0371 of $0.0500"],
    scenes=[
        H("One runaway loop can *burn your whole AI budget*. Here is a *short guard* that stops it.",
          "One runaway loop can burn through your whole AI budget. Here is a short guard in Java that stops it.",
          "Token cost budget"),
        FLOW("Check before you spend", [N("Count tokens", "input and output"), N("Price them", "output costs more"), N("Fits the budget?", "spent plus cost", "warn"), N("Yes: run it", "add to the total", "good"), N("No: block it", "skip the call", "bad")],
             "The plan has three steps. Count the tokens of the request, input and output. Price them, and note that output tokens usually cost more. Then check that the cost still fits in the budget. If it does, run it and add to the total. If not, block it."),
        CODE("CostTracker.java", [11, 21], "Price it, then check the budget", [[11, 13], [14, 17], [18, 20]],
             "In code, we keep money as whole numbers, in millionths of a dollar, so there are no rounding errors. The cost is the input tokens times the input price, plus the output tokens times the output price, divided by a million. If the total spent plus this cost goes over the budget, we print a block message, and skip it. Otherwise, we add it to the total."),
        BARS("Where the 50,000 budget went", [dict(caption="millionths of a dollar", items=[["request 1", 8100], ["request 2", 24000], ["request 3", 4950], ["left", 12950]])],
             "Here is where the budget went. The first three requests cost eight thousand one hundred, twenty four thousand, and four thousand nine hundred fifty. That leaves twelve thousand nine hundred fifty.",
             max=50000, fmt="{:,.0f}", tones=["warn", "warn", "warn", "good"]),
        OUT("Real output from this run",
            "And the real output. Request four would cost forty thousand five hundred, and only twelve thousand nine hundred fifty is left, so it is blocked. Request five is blocked too. We spent three point seven one cents of a five cent budget. The prices here are made up, so check your provider's real prices."),
        ST("Why it matters", "Budgets turn surprises into errors.",
           "This matters because a budget turns a surprise bill into an error you can handle. Real systems keep a budget per user, or per day, and log every call, so you can see where the money goes."),
        ST("Takeaway", "Count it, price it, cap it.",
           "So count it, price it, and cap it. That is three more tools for your AI toolbox. Next, we start running experiments, beginning with how to split documents for retrieval."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
