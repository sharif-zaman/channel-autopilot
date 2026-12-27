"""One-off: writes videos/<id>/short.yaml for 037-048 (standalone Shorts). Edit the yaml files directly afterwards."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
# id, title, expect substring, hook text, hook narration, output narration, takeaway text, takeaway narration
S = [
 ("037-matrix-multiply", "Same Math, Different Speed in Java", "same result: true", ["same result", "speedup"],
  "Same math. Same answer. One loop order is *much slower*.", "Same math. Same answer. One loop order is much slower.",
  "Both orders give the same result. The second reads memory in a straight line, and the timing on screen shows the gap on this run.", "Access memory *in order*.", "Access memory in order."),
 ("038-gradient-descent", "When the Learning Rate Is Too Big", "lr 0.20 after 100 steps", ["lr 0.05", "lr 0.20"],
  "Learning rate *0.05* learns. Learning rate *0.20* explodes.", "Learning rate point zero five learns. Learning rate point two explodes.",
  "A good rate lands on the answer. A rate that is too big overshoots further every step, until the numbers blow up.", "Too big *diverges*. Watch the loss.", "Too big diverges. Watch the loss."),
 ("039-cross-entropy", "Why Models Train on Cross-Entropy", "p=0.01  cross-entropy 4.605  squared 0.980", ["p=0.90", "p=0.01"],
  "Confident and wrong? *Punish it hard.*", "Confident and wrong? Punish it hard.",
  "At one percent on the right answer, cross entropy is four point six. Squared error is at most about one.", "Cross-entropy *punishes confident mistakes*.", "Cross entropy punishes confident mistakes."),
 ("040-training-loop", "A Tiny LLM Learns in 400 Steps", "epoch 400  loss 0.834", ["epoch   0", "epoch 400"],
  "Watch a tiny language model go from *guessing* to *knowing*.", "Watch a tiny language model go from guessing to knowing.",
  "The loss falls from two point four eight five, the cost of guessing, to zero point eight three four. It only memorizes one short sentence.", "Predict. Measure. *Step.* Repeat.", "Predict. Measure. Step. Repeat."),
 ("041-embedding-layer", "An Embedding Layer Is a Lookup Table", "one-hot x matrix == row lookup: true", ["one-hot", "rows changed"],
  "An embedding layer is *just a table of rows*.", "An embedding layer is just a table of rows.",
  "The one hot multiplication and the row lookup are equal. And one training update changed only the row that was used.", "Embedding = a *learned lookup table*.", "An embedding is a learned lookup table."),
 ("042-positional-encoding", "Why Word Order Needs Help", "with positions: dog looks the same first or last: false", ["dog looks"],
  "Dog bites man. Man bites dog. *Attention alone can't tell.*", "Dog bites man. Man bites dog. Attention alone cannot tell.",
  "Without positions, dog looks the same first or last. Add a position signal, and it looks different.", "Add *position* before attention.", "Add position before attention."),
 ("043-transformer-block", "A Transformer Block in 80 Lines", "first token output unchanged: true", None,
  "A *transformer block* in about eighty lines of Java.", "A transformer block, in about eighty lines of Java.",
  "Three tokens in, three tokens out. Change only the last token, and the first token's output stays the same. That is the causal mask.", "Attention + feed-forward, with *shortcuts*.", "Attention plus feed forward, with shortcuts."),
 ("044-kv-cache", "KV Cache: 4224 to 192", "projections with cache: 192", None,
  "Don't redo the work for the *first 99 words*.", "Do not redo the work for the first ninety nine words.",
  "Same outputs, with about twenty two times fewer projections. The price is memory for the cache.", "Don't recompute. *Cache it.*", "Do not recompute. Cache it."),
 ("045-sampling-loop", "How an LLM Picks the Next Word", "greedy : the the the the", None,
  "An LLM writes by *picking one token*, again and again.", "An LLM writes by picking one token, again and again.",
  "Greedy gets stuck repeating. Higher temperatures add variety, and mistakes. The text is gibberish because this toy sees one character.", "Pick. Append. *Repeat.*", "Pick. Append. Repeat."),
 ("046-perplexity", "What Is Perplexity?", "model on new text: perplexity 6.81", None,
  "How do you *score* a language model? *Perplexity.*", "How do you score a language model? Perplexity.",
  "Random guessing scores thirteen, the vocabulary size. The model is better on its own text than on new text.", "Perplexity: *e to the average loss*.", "Perplexity is e to the average loss."),
 ("047-save-load-weights", "Save and Load Model Weights in Java", "loaded weights equal: true", None,
  "A trained model is *just numbers*. Save them.", "A trained model is just numbers. Save them.",
  "Every number comes back identical, and a file that is not ours is rejected.", "Header. Shape. Numbers. *Check on load.*", "Header, shape, numbers. Check on load."),
 ("048-mini-llm-end-to-end", "A Mini LLM in One Java File", "3. load: same weights = true", None,
  "Train. Save. Load. *Write.* A mini LLM in one file.", "Train. Save. Load. Write. A mini language model in one file.",
  "Perplexity falls from twelve to two point three, the weights survive a save and load, and the model writes. The writing is gibberish, but every piece works.", "The big ones *scale up* these pieces.", "The big ones scale up these pieces."),
]
for vid, title, expect, only, htext, hnar, onar, ttext, tnar in S:
    out = dict(kind="output", heading="Real output", narration=onar)
    if only:
        out["only"] = only
    d = dict(title=title, expect=[expect], scenes=[
        dict(kind="hook", text=htext, sub="Java demo", pad=0.3, narration=hnar),
        out,
        dict(kind="statement", heading="Takeaway", text=ttext, narration=tnar)])
    (ROOT / "videos" / vid / "short.yaml").write_text(yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid)
