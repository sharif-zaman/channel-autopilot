"""One-off: writes video.yaml for 019-021. After this, edit the yaml files directly."""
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
MEAS = "Measured: LLM Experiments in Java"
V = {}
V["019-chunk-size"] = dict(
    id="019-chunk-size", title="RAG Chunk Size Experiment: What Size Finds the Answer? (Java)",
    description=("We measured how chunk size changes whether a RAG retriever finds the right answer. A small test document with twelve services, "
                 "twelve questions, and five chunking settings, all in plain Java.\n\n"
                 "This is a toy: the retriever counts words instead of using real embeddings, and the document is synthetic, so the exact numbers will differ on your data. "
                 "The method is the point.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/019-chunk-size."),
    tags=["RAG", "chunk size", "chunking", "retrieval", "experiment", "Java", "AI explained"], category_id="28", playlist=MEAS,
    thumbnail_text="*CHUNK SIZE* TESTED", thumbnail_sub="RAG experiment in Java", main_class="ChunkSize",
    expect=["size 250 step 250:  2 chunks, found  7 of 12, 250 words sent",
            "size  60 step  30: 16 chunks, found  6 of 12,  60 words sent"],
    scenes=[
        H("Split your documents the *wrong way* and the answer *disappears*. We *measured* five ways.",
          "Split your documents the wrong way, and the answer disappears. We measured five ways of splitting, in plain Java.",
          "RAG chunk size"),
        FLOW("The experiment", [N("Document", "twelve services, one fact each"), N("Split into chunks", "five settings"), N("Ask 12 questions", "best chunk per question", "warn"), N("Count", "answer inside the chunk?", "good")],
             "Here is the experiment. One document describes twelve services, and each has a retry limit. We split it into chunks five different ways. Then we ask twelve questions, one per service. For each question we take the best matching chunk, and count how often the right answer is inside it."),
        CODE("ChunkSize.java", [44, 48], "Cut the words into chunks", [[44, 45], [46, 47]],
             "The splitting is simple. We walk along the words. Each chunk takes a number of words, called the size. And the step says how far we move before the next chunk. If the step is smaller than the size, chunks overlap."),
        CODE("ChunkSize.java", [50, 62], "Retrieve, then check the answer", [[50, 53], [54, 57], [58, 61]],
             "For each question, we score every chunk and keep the best one. We also add up how many words that chunk holds, since that is what we would send to the model. Then we check one thing. Does the chunk contain the full right answer sentence?"),
        BARS("Answers found, out of 12", [dict(caption="questions answered", items=[["10 words", 2], ["30 words", 4], ["90 words", 3], ["250 words", 7], ["60, overlap", 6]])],
             "Here are the results. Ten word chunks found two answers out of twelve. Thirty words found four. Ninety words found three. Two hundred fifty words found seven. And sixty word chunks with overlap found six.",
             max=12, fmt="{:.0f}", tones=["bad", "warn", "warn", "good", "good"]),
        OUT("Real output from this run",
            "And the real output. Look at the last two lines. Two hundred fifty word chunks found seven answers, but sent two hundred fifty words with every question. Sixty word chunks with overlap found six, and sent only sixty words. That is a much better deal."),
        BUL("What to take from this", ["Tiny chunks lose the context", "Huge chunks cost more and dilute", "Overlap helped: 6 found at 60 words vs 3 at 90", "Small test, noisy: measure on your own documents"],
            "So what did we learn? Tiny chunks lose the context, like which service a number belongs to. Huge chunks work better here, but cost more, and in real documents they can dilute the match. Overlap helped a lot. And one caution. This is a small test with a word counting retriever, so the numbers are noisy. Measure on your own documents."),
        ST("Takeaway", "Do not guess a chunk size. Measure it.",
           "So do not guess a chunk size. Measure it, with questions you know the answers to. Next, we measure what temperature and top p really do to a model's word choices."),
    ])
V["020-temp-vs-top-p"] = dict(
    id="020-temp-vs-top-p", title="Temperature vs Top-p: What Each One Really Does (Measured in Java)",
    description=("Temperature and top-p both change how an LLM picks the next word. We ran ten thousand picks for five settings on one fixed set of scores and counted what happened.\n\n"
                 "The ten words and their scores are made up, not from a real model, so this shows how the two settings behave, not how any real model answers.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/020-temp-vs-top-p."),
    tags=["temperature", "top-p", "sampling", "LLM", "experiment", "Java", "AI explained"], category_id="28", playlist=MEAS,
    thumbnail_text="*TEMPERATURE* VS *TOP-P*", thumbnail_sub="Measured in Java", main_class="Sampling",
    expect=["temp 2.0           top word 24.4%  distinct 10  odd picks 21.1%",
            "temp 1.0, top-p 0.9 top word 42.2%  distinct  5  odd picks  0.0%"],
    scenes=[
        H("Same scores. Five settings. *Ten thousand picks* each. Which one *stops the weird words*?",
          "Same scores, five settings, ten thousand picks each. Which one stops the weird words? We measured it in Java.",
          "Temperature vs top-p"),
        FLOW("Two different knobs", [N("Scores", "one per word"), N("Temperature", "reshapes the odds", "warn"), N("Top-p", "cuts the unlikely tail", "bad"), N("Pick", "randomly from what is left", "good")],
             "Both settings change how the next word is picked, but in different ways. Temperature reshapes the odds. A low temperature makes the likely words even more likely. A high temperature flattens them. Top p works differently. It keeps only the most likely words, until their odds add up to p, and throws the rest away."),
        CODE("Sampling.java", [10, 15], "Temperature: divide the scores", [[10, 13], [14, 14]],
             "In code, temperature divides every score before the exponential. Small temperature, bigger gaps between scores. Large temperature, smaller gaps. Then we divide by the sum, so the odds add up to one."),
        CODE("Sampling.java", [24, 31], "Top-p: keep the top until p", [[24, 28], [30, 31]],
             "For top p, we go through the words from most likely to least likely. We keep each one, and add up their odds. As soon as the total reaches p, we stop. Everything else stays at zero. Then we scale the kept odds so they add up to one."),
        BARS("Odd picks: sixth most likely word or lower", [dict(caption="percent of 10,000 picks", items=[["temp 0.5", 0.7], ["temp 1.0", 7.2], ["temp 2.0", 21.1], ["2.0 + top-p", 13.6], ["1.0 + top-p", 0.0]])],
             "We counted odd picks, meaning picks of the sixth most likely word or lower. At temperature point five, that is under one percent. At one, seven percent. At two, twenty one percent. Add top p point nine to temperature two, and it drops to thirteen point six. And top p point nine at temperature one gives zero.",
             max=25, fmt="{:.1f}%", tones=["good", "warn", "bad", "warn", "good"]),
        OUT("Real output from this run",
            "Here is the real output. Look at the last two lines. Temperature two with top p still picks odd words thirteen point six percent of the time, because top p kept seven words. Temperature one with top p kept only five words, and never picked an odd one. The top word was chosen forty two percent of the time."),
        BUL("What to take from this", ["Temperature changes the odds of every word", "Top-p removes the unlikely tail", "Together they interact", "Made-up scores: the pattern is the lesson"],
            "So what do these do? Temperature changes the odds of every word. Top p removes the unlikely tail. And together they interact. A high temperature makes the tail bigger, so top p has to keep more words. Remember, the scores are made up, so the pattern is the lesson, not the exact numbers."),
        ST("Takeaway", "Temperature spreads. Top-p trims.",
           "Temperature spreads the odds. Top p trims the tail. Next, we measure what you give up when you shrink a model from eight bits to four."),
    ])
V["021-int8-vs-int4"] = dict(
    id="021-int8-vs-int4", title="int8 vs int4 Quantization: How Much Error Do You Pay? (Java)",
    description=("Quantization stores model weights with fewer bits. We compared int8, int4, and int4 with small groups on 4096 random weights and measured the error.\n\n"
                 "The weights are random numbers with a few large outliers, not weights from a real model. Real results depend on the model.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/021-int8-vs-int4."),
    tags=["quantization", "int8", "int4", "LLM", "experiment", "Java", "AI explained"], category_id="28", playlist=LLM,
    thumbnail_text="*INT8* VS *INT4*", thumbnail_sub="How much error? Measured", main_class="BitsCompared",
    expect=["int8 whole      8.0 bits/weight  mean error 0.00178  dot error 0.1287",
            "int4 groups 32  5.0 bits/weight  mean error 0.00458  dot error 0.4221"],
    scenes=[
        H("Going from *8 bits to 4 bits* made the error *eighteen times bigger*. One trick *wins most of it back*.",
          "Going from eight bits to four bits made the error about eighteen times bigger. And one trick wins most of it back. We measured it in Java.",
          "int8 vs int4"),
        FLOW("Round-trip test", [N("Weights", "4096 random numbers"), N("Quantize", "round to few levels", "warn"), N("Dequantize", "scale back up"), N("Compare", "against the originals", "good")],
             "The test is a round trip. We take the weights, round them to a small set of levels, which is quantization. Then scale them back up, and compare with the originals. The scale is the largest weight, divided by the largest level. Eight bits has a hundred twenty seven levels each side. Four bits has only seven."),
        CODE("BitsCompared.java", [6, 17], "Scale, round, scale back", [[6, 8], [9, 11], [12, 15]],
             "Here is the code. For each group of weights, we find the largest absolute value. The scale is that value, divided by the largest level. Then each weight is divided by the scale, rounded to a whole number, and multiplied back. A group can be the whole array, or just thirty two weights."),
        BUL("The test setup", ["4096 random weights, bell shaped", "Eight big outliers, twelve times larger", "200 random inputs", "Error: typical gap in the dot product"],
            "The setup. Four thousand ninety six random weights, bell shaped. Every five hundred twelfth weight is made twelve times larger, so there are eight outliers, like real models often have. Then two hundred random inputs. The error we report is the typical gap between the exact dot product and the quantized one."),
        BARS("Typical error in the dot product", [dict(caption="lower is better", items=[["int8 whole", 0.13], ["int4 whole", 2.36], ["int4 groups of 32", 0.42]])],
             "Here are the results. Int eight has a typical error of point one three. Int four, over the whole array, is two point three six. That is about eighteen times worse. But int four with groups of thirty two is point four two, about five and a half times better than the whole array version.",
             max=2.5, fmt="{:.2f}", tones=["good", "bad", "warn"]),
        OUT("Real output from this run",
            "And the real output, with the memory cost on each line. Int eight uses eight bits per weight. Int four uses four. The grouped version uses five, because each group of thirty two weights also stores a thirty two bit scale. Real systems often use smaller scales, so it costs less. The outliers are why the whole array version suffers. One big weight sets the scale for everyone."),
        ST("Takeaway", "Fewer bits cost accuracy. Groups buy some back.",
           "So fewer bits cost accuracy, and groups buy some of it back for a little extra memory. The weights here are random, so check any real model on real tasks. Next, we compare two ways of searching vectors, exact search and a fast approximate one."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
