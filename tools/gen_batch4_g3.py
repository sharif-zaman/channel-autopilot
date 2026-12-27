"""One-off: writes video.yaml for 043-045. After this, edit the yaml files directly."""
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


MINI = "Mini LLM in Java"
V = {}
V["043-transformer-block"] = dict(
    id="043-transformer-block", title="What Is Inside a Transformer Block? A Tiny One in Java",
    description=("A transformer block is two steps wrapped in shortcuts: attention, then a small feed-forward network, each added back to its input. "
                 "This video builds one in Java with 3 tokens and 4 numbers per token, and checks the key property of a language-model block: with a causal mask, changing the last token does not change the output for the first token.\n\n"
                 "Caveats: one head, one block, random untrained weights, and layer norm without learned scale. Real models stack many blocks, use several attention heads, and differ in details such as where the normalization goes.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/043-transformer-block."),
    tags=["transformer", "attention", "residual connection", "feed-forward", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="INSIDE A *TRANSFORMER*", thumbnail_sub="A tiny block in Java", main_class="Block",
    expect=["input 3x4 -> output 3x4", "first token output unchanged: true", "last token output changed: true"],
    scenes=[
        H("A *transformer block* in about *80 lines* of Java.",
          "A transformer block, in about eighty lines of Java. It is attention from video thirteen, plus one more idea, wrapped in shortcuts.",
          "Mini LLM in Java, part 7"),
        FLOW("One block", [N("Normalize", "keep numbers in range"), N("Attention", "mix in earlier tokens", "warn"), N("Add back", "residual shortcut", "good"), N("Feed-forward", "think per token, add back", "bad")],
             "Here is one block. First normalize the numbers, so they stay in a sensible range. Then attention mixes in information from earlier tokens, and the result is added back to the input. That shortcut is called a residual. Then a small feed forward network processes each token on its own, and its result is added back too."),
        CODE("Block.java", [38, 50], "Attention with a causal mask", [[38, 38], [43, 47], [48, 49]],
             "This is attention, with one important detail. For token i, the loop only goes up to i, so a token can only look back, never forward. That is the causal mask. First we make queries, keys and values. Then we score, softmax, and mix the values."),
        CODE("Block.java", [61, 67], "The block: two steps, two shortcuts", [[62, 62], [63, 66]],
             "And here is the block itself. Normalize, run attention, and add the result to the input. Then normalize again, expand with the first weight matrix, keep only positive values, shrink back with the second matrix, and add the result again."),
        OUT("Real output from this run",
            "Here is the real output. Three tokens with four numbers each go in, and three tokens with four numbers each come out. The shape stays the same, so blocks can be stacked. Then the test. We change only the last token. The first token's output is unchanged, which is what the causal mask promises. And the last token's output does change."),
        BUL("Honest notes", ["One head, one block, random weights", "Nothing here is trained", "Real models stack many blocks", "Details differ: where normalization goes, how many heads"],
            "Honest notes. This block has one head, and random untrained weights. Real models stack many blocks, use several heads, and differ in details, like where the normalization goes. But the pieces are the ones you just saw."),
        ST("Takeaway", "Attention + feed-forward, with shortcuts.",
           "So a block is attention, plus a feed forward network, with shortcuts. Next, why generating text is faster with a key value cache."),
    ])
V["044-kv-cache"] = dict(
    id="044-kv-cache", title="KV Cache in Java: Cutting 4,224 Projections to 192",
    description=("When a model writes text one token at a time, each new token needs the keys and values of all earlier tokens. Recomputing them every step repeats the same work. "
                 "This video generates 64 steps both ways in Java: without a cache it does 4,224 matrix-vector projections, with a cache it does 192, and the outputs are identical.\n\n"
                 "Caveats: this saves the key and value projections, not the attention scores, which still look at every earlier token. The cache also costs memory: here 1,024 numbers, and it grows with every token. One head and 8 numbers per token.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/044-kv-cache."),
    tags=["KV cache", "inference", "attention", "LLM", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="KV CACHE: *4224 TO 192*", thumbnail_sub="Faster text generation, in Java", main_class="KvCache",
    expect=["same outputs: true", "projections without cache: 4224", "projections with cache: 192"],
    scenes=[
        H("Writing the *100th word* should not redo the work for the *first 99*.",
          "Writing the hundredth word should not redo the work for the first ninety nine. A key value cache avoids that. Here is the count, in Java.",
          "Mini LLM in Java, part 8"),
        BUL("The waste", ["A model writes one token at a time", "Each new token attends to all earlier ones", "Earlier keys and values never change", "So save them instead of recomputing"],
            "Here is the waste. A model writes one token at a time, and each new token attends to all earlier tokens, using their keys and values. But the earlier keys and values never change. So instead of recomputing them at every step, save them."),
        CODE("KvCache.java", [45, 55], "Without a cache: redo everything", [[47, 54]],
             "Without a cache, at every step we loop over all the earlier tokens, and compute their keys and values again. We count every projection."),
        CODE("KvCache.java", [57, 65], "With a cache: add one", [[60, 64]],
             "With a cache, each step adds just one new key and one new value to the lists, then attends over the lists."),
        OUT("Real output from this run",
            "Here is the real output, for sixty four steps. The two versions give the same outputs. Without the cache, we did forty two hundred twenty four projections. With the cache, one hundred ninety two. That is about twenty two times fewer. And the cache holds one thousand twenty four numbers."),
        BUL("Honest notes", ["Saves projections, not attention scores", "The cache grows with every token", "Real models: many layers and heads", "Memory is the cost of the speedup"],
            "Honest notes. The cache saves the projections, but attention still looks at every earlier token. And the cache costs memory. It grows with every token, and in real models, with every layer and head. So the speed up is paid for with memory."),
        ST("Takeaway", "Don't recompute. Cache it.",
           "So do not recompute what never changes. Cache it. Next, how the model picks each next token, with the sampling loop."),
    ])
V["045-sampling-loop"] = dict(
    id="045-sampling-loop", title="Temperature and Sampling in Java: How a Model Writes Text",
    description=("A language model writes by repeating one step: get probabilities for the next token, pick one, add it, repeat. "
                 "This video runs that loop in Java on a tiny character model built from counts, with greedy picking and three temperatures, to show why greedy repeats itself and high temperature gets messy.\n\n"
                 "Caveats: the model only sees the previous character and was built from one 44-character sentence, so all of the output is gibberish; what matters is the behavior of the loop. The counts are the table that training with cross-entropy, as in video 40, approaches for a model like this. Temperature here rescales the counts, which is the same as dividing log-counts by the temperature.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/045-sampling-loop."),
    tags=["sampling", "temperature", "text generation", "greedy decoding", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="HOW AN LLM *PICKS WORDS*", thumbnail_sub="Sampling loop in Java", main_class="Generate",
    expect=["greedy : the the the the", "temp 1.0: "],
    scenes=[
        H("An LLM writes by *one step, repeated*: *pick the next token*.",
          "A language model writes by repeating one step. Pick the next token. Here is the loop in Java, with a tiny model.",
          "Mini LLM in Java, part 9"),
        FLOW("The generation loop", [N("Probabilities", "for the next token"), N("Pick", "greedy or random", "warn"), N("Append", "add it to the text", "good"), N("Repeat", "until done", "bad")],
             "The loop has four steps. Get the probabilities for the next token. Pick one, either the most likely, or a random one using those probabilities. Append it to the text. And repeat, until done."),
        CODE("Generate.java", [15, 27], "Pick randomly, shaped by temperature", [[17, 20], [21, 26]],
             "Here is the random pick. Every count is raised to the power of one over the temperature. A low temperature makes the likely options even more likely. A high temperature flattens the differences. Then we draw a random number, and walk through the options until it is used up."),
        CODE("Generate.java", [29, 35], "The loop", [[32, 33]],
             "And here is the loop itself. Start with one character. Then, again and again, look at the last character, pick the next one, and add it to the text."),
        OUT("Real output from this run",
            "Here is the real output, forty characters each. Greedy, which always takes the most likely character, gets stuck, and repeats the word the. Temperature point five writes mostly familiar pieces. Temperature one mixes them more. At temperature two, the words fall apart more often. The text is gibberish, because this model only sees one character, but the behavior is the point."),
        BUL("Honest notes", ["Model sees one character: gibberish", "One 44-character sentence of data", "Greedy loops; randomness adds variety and mistakes", "Real systems often also trim: top-k, top-p (video 20)"],
            "Honest notes. This model only sees one character, and learned from one short sentence, so the text is gibberish. But the pattern is real. Greedy can loop, and randomness adds variety, and mistakes. Real systems often also trim the unlikely options, with top k or top p, like in video twenty."),
        ST("Takeaway", "Pick. Append. Repeat.",
           "So generation is a loop. Pick, append, repeat. Next, how to measure whether a model is any good, with perplexity."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
