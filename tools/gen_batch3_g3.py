"""One-off: writes video.yaml for 031-033. After this, edit the yaml files directly."""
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

HOW = "How We Got Here"
AGENTS = "AI Agents and MCP in Java"
V = {}
V["031-rnn-vs-attention"] = dict(
    id="031-rnn-vs-attention", title="Why Attention Replaced RNN Memory: A Toy Demo in Java",
    description=("Older translation models squeezed a whole sentence into one fixed-size vector. In 2014 Bahdanau, Cho and Bengio let the decoder look back at the source words instead, and in 2017 the Transformer used attention alone. "
                 "This video shows the difference with a toy in Java: a fading memory versus a direct look-back.\n\n"
                 "The toy is a cartoon: random vectors, a fixed fading rate, and a look-back that already points at word 1. Real attention learns what to look for, and gated RNNs such as LSTMs remember longer than ours.\n\n"
                 "Sources: Bahdanau, Cho, Bengio, Neural Machine Translation by Jointly Learning to Align and Translate, arXiv 1409.0473 (September 2014): https://arxiv.org/abs/1409.0473 . "
                 "Vaswani et al., Attention Is All You Need, arXiv 1706.03762 (June 2017): https://arxiv.org/abs/1706.03762\n\n"
                 "Code: see the repository linked on the channel page, folder videos/031-rnn-vs-attention."),
    tags=["attention", "RNN", "transformer", "history of AI", "Bahdanau", "Java", "How we got here"], category_id="28", playlist=HOW,
    thumbnail_text="RNN *FORGETS*. ATTENTION *LOOKS BACK*", thumbnail_sub="A toy demo in Java", main_class="MemoryDemo",
    expect=[" 3 words: memory  0.57, look-back 0.99 (similarity to word 1)", "12 words: memory -0.21, look-back 0.99 (similarity to word 1)"],
    scenes=[
        H("Old models squeezed a whole sentence into *one small memory*. Attention let them *look back*.",
          "Old translation models squeezed a whole sentence into one small memory. Attention let them look back at every word. Here is a toy of that difference, in Java.",
          "How we got here: attention"),
        BUL("Two papers", ["Sep 2014: Bahdanau, Cho, Bengio", "A fixed-length vector is a bottleneck", "Fix: soft-search the source words", "Jun 2017: Transformer, based solely on attention"],
            "Here is the history, from the papers themselves. In September twenty fourteen, Dzmitry Bahdanau, Kyunghyun Cho and Yoshua Bengio wrote that encoding a sentence in a fixed length vector is a bottleneck. Their fix was to let the model automatically soft search the source words that matter for each word it writes. In June twenty seventeen, Vaswani and colleagues proposed the Transformer, based solely on attention. They reported twenty eight point four BLEU on English to German translation, and forty one point eight on English to French."),
        FLOW("Two ways to remember", [N("Old way", "one memory, updated word by word"), N("Problem", "old words get mixed away", "bad"), N("Fix", "look back at every word", "warn"), N("Attention", "weighted mix, as in video 13", "good")],
             "Here are the two ideas. A compressed memory keeps one state, and updates it with every new word. Each update mixes the old state with the new word, so old words fade. Look back works differently. At the end, it scores every earlier word against what it is looking for, and mixes the words using those scores. That is attention, the same idea as video thirteen."),
        CODE("MemoryDemo.java", [26, 34], "Compressed memory: it fades", [[28, 31]],
             "The compressed memory is one list of numbers. For every word, the new state is point seven times the old state, plus point three times the new word. So after each word, the older words count a little less."),
        CODE("MemoryDemo.java", [37, 48], "Look back at every word", [[39, 42], [44, 47]],
             "The look back scores every word against the query, with a dot product, and turns the scores into weights. Then it mixes all the words using those weights. No word fades, because every word is still there to be looked at."),
        OUT("Real output from this run",
            "Here is the real output. We measure how similar the result is to word one. With three words, the fading memory still keeps point five seven. At twelve words, it is minus point two one, which means nothing useful is left of word one. The look back keeps point nine nine at every length up to twenty four words, and point nine eight at forty eight."),
        BUL("How honest is this toy?", ["Our query already points at word 1", "Real attention learns its queries", "LSTM-style gates make RNNs remember longer", "Random vectors, fixed fading rate"],
            "Now the honesty check. This is a cartoon. Our look back already knows to look for word one, while real attention learns what to look for. Real recurrent networks also have gates, as in the LSTM, which let them remember much longer than our simple fading. And the words are random vectors. What the toy does show is the shape of the problem. A single compressed memory loses old words, while a look back keeps direct access to all of them."),
        ST("Takeaway", "Next: how Java itself changed.",
           "That is why attention won. Next, a short break from AI history, with the history of Java itself, from classes with boilerplate to records and pattern matching."),
    ])
V["032-java-records-patterns"] = dict(
    id="032-java-records-patterns", title="Java Records and Pattern Matching: Before vs After (Java 21)",
    description=("Modern Java needs far less code for data classes and type checks. This video compares the old way and the new way: a Point class as a 27-line class and as a one-line record, and a describe method with instanceof casts and with a switch pattern.\n\n"
                 "Release history from Oracle's Java language changes summary: switch expressions are final in Java 14; records and pattern matching for instanceof in Java 16; sealed classes in Java 17; pattern matching for switch and record patterns in Java 21. "
                 "https://docs.oracle.com/en/java/javase/21/language/java-language-changes-summary.html\n\n"
                 "The new-style code needs Java 21 or newer.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/032-java-records-patterns."),
    tags=["Java 21", "records", "pattern matching", "sealed classes", "Java", "How we got here"], category_id="28", playlist=HOW,
    thumbnail_text="*27 LINES* TO *1 LINE*", thumbnail_sub="Java records and patterns", main_class="Compare",
    expect=["describe: int 7 | text hi | point 3,4 | other 2.5", "old and new give the same answers: true"],
    scenes=[
        H("Java once needed *27 lines* for a point class. Now it takes *one*.",
          "Java once needed twenty seven lines for a simple point class. Now it takes one. Let us compare the old way and the new way, with code that runs.",
          "How we got here: modern Java"),
        FLOW("When each feature became final", [N("Java 14", "switch expressions"), N("Java 16", "records, instanceof patterns", "good"), N("Java 17", "sealed classes", "good"), N("Java 21", "switch patterns, record patterns", "good")],
             "Here is when the features arrived, from Oracle's language changes summary. Switch expressions became a standard feature in Java fourteen. Records, and pattern matching for instanceof, in Java sixteen. Sealed classes in Java seventeen. And pattern matching for switch, with record patterns, in Java twenty one. Most of them were previews in earlier releases first. The new style code in this video needs Java twenty one."),
        CODE("OldStyle.java", [1, 11], "Before: fields, constructor, getters", [[2, 3], [5, 8], [10, 11]],
             "Before records, a simple data class started like this. Two private final fields. A constructor that copies the arguments. And a getter for each field."),
        CODE("OldStyle.java", [13, 26], "Before: equals, hashCode, toString", [[13, 18], [20, 22], [24, 26]],
             "And then, by hand, you needed an equals method, a hash code method, and a to string method. All of it is routine, and one wrong comparison is a bug. Total, twenty seven lines, for a class that only holds two numbers."),
        CODE("NewStyle.java", [1, 12], "After: a record and a switch", [[1, 1], [5, 10]],
             "The same thing as a record is one line. The compiler writes the constructor, the getters, equals, hash code and to string. And below it, the new describe method uses a switch with patterns. Each case checks the type and names the value in one step. Even the record is taken apart in the case line, which is a record pattern."),
        CODE("OldStyle.java", [30, 42], "Before: instanceof and casts", [[31, 33], [37, 39]],
             "For comparison, here is the old describe method. For every type, an instanceof check, then a cast to a new variable, and only then can you use the value. Thirteen lines, against eight for the switch."),
        BARS("Lines of code, as shown on screen", [dict(caption="lines", items=[["Point: old class", 27], ["Point: record", 1], ["describe: casts", 13], ["describe: switch", 8]])],
             "Here is the comparison, counted from the code on screen. The point class is twenty seven lines the old way, and one line as a record. The describe method is thirteen lines with instanceof and casts, and eight with a switch pattern.",
             max=27, fmt="{:.0f}", tones=["bad", "good", "bad", "good"]),
        OUT("Real output from this run",
            "And both versions behave the same. The old class and the record print almost the same text, and both say equals is true. Describing an integer, a string, a point and a decimal number gives the same four answers, and the program confirms that the old and new methods agree."),
        ST("Takeaway", "Less boilerplate, same behavior.",
           "So modern Java gives you less boilerplate, with the same behavior. Sealed classes, which we did not show here, add one more thing, a closed list of types, so the compiler can check you handled every case. Next, back to AI work, with a fake language model server for testing."),
    ])
V["033-mock-llm-server"] = dict(
    id="033-mock-llm-server", title="Test Your AI App Without an API Key: A Mock LLM Server in Java",
    description=("You can test code that calls an LLM API without an API key, without paying, and without waiting. This video builds a tiny mock server with the JDK's built-in HTTP server, and tests a client against it, including a 429 rate limit error that is retried.\n\n"
                 "The mock only checks your app's logic. It says nothing about the quality of a real model, and real APIs return richer JSON than our one-line reply.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/033-mock-llm-server."),
    tags=["mock server", "testing", "LLM API", "HttpServer", "HttpClient", "Java", "AI explained"], category_id="28", playlist=AGENTS,
    thumbnail_text="TEST AI *WITHOUT AN API KEY*", thumbnail_sub="Mock LLM server in Java", main_class="MockLlm",
    expect=["attempt 1 -> HTTP 429", "mock server saw 2 requests"],
    scenes=[
        H("Test your AI app *without an API key*, *without paying*, and *without waiting*.",
          "You can test your AI app without an API key, without paying, and without waiting. Here is how, in Java.",
          "Mock LLM server"),
        FLOW("The test setup", [N("Your app", "the code under test"), N("HTTP request", "to localhost", "warn"), N("Mock server", "scripted replies: 429, then 200", "good"), N("Your app", "retries and gets the answer")],
             "Here is the setup. Your app thinks it is calling a language model over HTTP. But the address is a small server on your own computer. We script what it says. The first reply is an error, four twenty nine, too many requests. The second reply is a normal answer. Then we check that your app handled it."),
        BUL("Why a mock", ["Free, fast and repeatable", "No API key in your tests", "You can force failures: 429, slow, bad JSON", "It tests your code, not the model"],
            "Why bother? A mock is free, fast, and gives the same answer every time. There is no API key in your tests. And you can force failures that are hard to trigger on a real service, like rate limits, slow replies, or broken data. The limit is that it tests your code, and says nothing about how good a real model is."),
        CODE("MockLlm.java", [12, 22], "A scripted server in the JDK", [[13, 14], [15, 21]],
             "The server is built into the JDK. We register a handler for the chat path. It saves the request body, so we can check it later. It takes the next status from our script, either two twenty nine or two hundred, and sends back a small JSON reply."),
        CODE("ChatClient.java", [12, 23], "The app code under test", [[13, 17], [18, 20]],
             "Here is the app code we are testing. It sends the prompt, and looks at the status. If it is two hundred, it returns the answer. Otherwise it prints the failure, and tries again, up to three times. The way it reads the answer is a shortcut. Real code should use a JSON library."),
        OUT("Real output from this run",
            "And the real output. Attempt one got an HTTP four twenty nine. The second attempt worked, and the answer is Paris. The mock server saw exactly two requests, and the last prompt is what we sent. No network, no key, no cost."),
        ST("Takeaway", "Script the failures. Test the retries.",
           "So script the failures, and test your retries, before you ever pay for a real call. Next, we make prompts reusable, with prompt templates in Java."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
