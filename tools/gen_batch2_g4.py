"""One-off: writes video.yaml for 022-024. After this, edit the yaml files directly."""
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
V["022-brute-vs-lsh"] = dict(
    id="022-brute-vs-lsh", title="Vector Search: Brute Force vs LSH, Measured in Java",
    description=("Exact vector search compares your query with every vector. LSH (locality-sensitive hashing) compares with only a small group of likely matches. "
                 "We built both in Java and counted comparisons and accuracy on 20,000 vectors.\n\n"
                 "The vectors are random and every query is a noisy copy of a stored vector, so real data will behave differently. We counted comparisons, not seconds.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/022-brute-vs-lsh."),
    tags=["vector search", "LSH", "approximate nearest neighbor", "embeddings", "experiment", "Java", "AI explained"], category_id="28", playlist=MEAS,
    thumbnail_text="*BRUTE FORCE* VS *LSH*", thumbnail_sub="Vector search measured in Java", main_class="LshSearch",
    expect=["LSH compares 212 vectors per query on average", "LSH found the exact best match for 172 of 200 queries"],
    scenes=[
        H("Compare against *20,000 vectors*, or just *212*? We measured what that *shortcut costs*.",
          "Compare a query against twenty thousand vectors, or just two hundred twelve? We measured what that shortcut costs, in plain Java.",
          "Exact vs approximate search"),
        FLOW("How LSH takes the shortcut", [N("Random planes", "ten per table"), N("Hash", "which side of each plane?", "warn"), N("Bucket", "similar vectors tend to share one", "good"), N("Compare only the bucket", "across 8 tables", "good")],
             "Here is the trick. Pick some random planes. For any vector, ask which side of each plane it is on. That gives a short code, the hash. Similar vectors tend to land on the same sides, so they often share a code, and a bucket. At search time, we only compare the query with the vectors in its bucket. We use eight tables with different planes, to give a good match more chances."),
        CODE("LshSearch.java", [16, 22], "The hash: one bit per plane", [[17, 20], [21, 21]],
             "The hash is short. For each plane, we take the dot product with the vector. If it is positive, we set one bit. Ten planes give a ten bit number. Vectors that point in similar directions get the same bits most of the time."),
        CODE("LshSearch.java", [62, 72], "Only compare the candidates", [[62, 66], [67, 72]],
             "At query time, we hash the query in every table, and collect the vectors from the matching buckets. Those are the candidates. Then we compare the query to only those, and keep the best one. The exact search does the same, but over all twenty thousand."),
        BARS("Vectors compared per query", [dict(caption="fewer is faster", items=[["brute force", 20000], ["LSH", 212]])],
             "Here is the saving. Brute force compares all twenty thousand vectors for each query. LSH compares two hundred twelve on average. That is about one percent.",
             max=20000, fmt="{:,.0f}", tones=["bad", "good"]),
        OUT("Real output from this run",
            "And the real output. LSH found the exact same best match as brute force for one hundred seventy two of two hundred queries. That is eighty six percent. So we compared about one percent of the vectors, and missed the best answer about one time in seven."),
        BUL("What to take from this", ["About 1% of the work, 86% exact matches", "More tables or fewer bits: more accurate, slower", "We counted comparisons, not seconds", "Random test data: tune on your own vectors"],
            "So what is the trade? About one percent of the work, for eighty six percent exact matches. You can tune it. More tables, or fewer bits, finds more, but compares more. We counted comparisons, not seconds, because hashing and memory cost time too. And the data here is random, with a planted match, so tune this on your own vectors."),
        ST("Takeaway", "Approximate search trades a little accuracy for a lot of work.",
           "So approximate search trades a little accuracy for a lot less work. Next, a different kind of search, how a model picks whole sentences, greedy search against beam search."),
    ])
V["023-greedy-vs-beam"] = dict(
    id="023-greedy-vs-beam", title="Greedy vs Beam Search: Why the Best Next Word Is Not Enough (Java)",
    description=("Picking the most likely next word at every step does not always give the most likely sentence. This video shows greedy search failing and beam search fixing it, on a tiny hand-made word table in Java.\n\n"
                 "The probabilities are invented to show the idea, not taken from a real model.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/023-greedy-vs-beam."),
    tags=["beam search", "greedy decoding", "LLM", "decoding", "Java", "AI explained"], category_id="28", playlist=LLM,
    thumbnail_text="*GREEDY* FAILS HERE", thumbnail_sub="Beam search in Java", main_class="BeamSearch",
    expect=["beam width 1: I will try   probability 0.170", "beam width 2: I can help   probability 0.360"],
    scenes=[
        H("Always picking the *best next word* gives you a *worse sentence*. Here is the proof, in *Java*.",
          "Always picking the best next word can give you a worse sentence. Here is a small proof, in Java.",
          "Greedy vs beam search"),
        FLOW("A tiny word table", [N("I", "start"), N("will 0.5", "then try 0.34, go 0.33, see 0.33", "warn"), N("can 0.4", "then help 0.9", "good"), N("may 0.1", "then help 0.6")],
             "Here is a tiny made-up language model. After the word I, the next word is will with probability point five, can with point four, or may with point one. After will, the options are almost evenly split. After can, the word help has probability point nine. So which two word continuation is the most likely overall?"),
        CODE("BeamSearch.java", [16, 26], "Keep the best few paths", [[16, 17], [18, 22], [25, 26]],
             "Beam search keeps several paths at once. The number is the beam width. At each step, every path in the beam is extended by every possible next word, and the score is the sum of log probabilities. Then we sort, and keep only the best few. With a width of one, this is greedy search."),
        BARS("Probability of the sentence found", [dict(caption="higher is better", items=[["width 1 (greedy)", 0.170], ["width 2", 0.360], ["width 3", 0.360]])],
             "Greedy search picks will, because point five beats point four. Then the best of three nearly equal words, try, at point three four. The sentence has probability point one seven. Beam search with width two also keeps can, which leads to help at point nine. That sentence has probability point three six, more than double.",
             max=0.4, fmt="{:.3f}", tones=["bad", "good", "good"]),
        OUT("Real output from this run",
            "And the real output. Width one gives, I will try, at point one seven oh. Width two gives, I can help, at point three six oh. And width three finds the same. A wider beam cost more work, since we track more paths, but here a width of two was enough."),
        BUL("What to take from this", ["Best word at each step is not best sentence", "Beam search tracks several paths", "Cost grows with the width", "Real chat models often sample instead"],
            "So the best word at each step does not always make the best sentence. Beam search tracks several paths at once, and the cost grows with the width. As far as I know, beam search is common in tasks like translation, while chat models more often sample, which is what we measured last time. The table here is made up, so the point is the idea."),
        ST("Takeaway", "Look ahead, or you can paint yourself into a corner.",
           "So greedy search can paint itself into a corner, and beam search looks ahead. Next, the last experiment in this series. Three ways to compare vectors, and whether they agree."),
    ])
V["024-cosine-dot-euclid"] = dict(
    id="024-cosine-dot-euclid", title="Cosine vs Dot Product vs Euclidean Distance: Do They Rank the Same? (Java)",
    description=("Vector search can score matches with cosine similarity, dot product, or Euclidean distance. We compared the top-10 results of all three on random vectors in Java, with and without equal vector lengths.\n\n"
                 "The vectors are random, not from a real embedding model. Check what your own embedding model recommends.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/024-cosine-dot-euclid."),
    tags=["cosine similarity", "dot product", "euclidean distance", "embeddings", "vector search", "Java", "AI explained"], category_id="28", playlist=MEAS,
    thumbnail_text="*COSINE* VS *DOT* VS *EUCLID*", thumbnail_sub="Do they rank the same?", main_class="Metrics",
    expect=["different lengths: cosine/dot 1.8, cosine/euclid 3.3, dot/euclid 0.1 (of 10)",
            "all length 1    : cosine/dot 10.0, cosine/euclid 10.0, dot/euclid 10.0 (of 10)"],
    scenes=[
        H("Three ways to score a match. On the *same data* they agree on *almost nothing*. Unless you do *one thing*.",
          "Three ways to score a match. On the same data, they agree on almost nothing. Unless you do one thing first. We measured it in Java.",
          "Which similarity?"),
        FLOW("Three scores for the same pair", [N("Cosine", "angle only, ignores length"), N("Dot product", "angle times lengths", "warn"), N("Euclidean", "straight line distance", "warn")],
             "Here are the three. Cosine similarity looks only at the angle between two vectors, and ignores their length. The dot product multiplies the angle and the lengths, so long vectors score higher. And Euclidean distance is the straight line distance between the two points, so it depends on both angle and length."),
        CODE("Metrics.java", [12, 20], "Three scores, one loop", [[13, 14], [15, 19]],
             "In code, we need the dot product, and the squared length of each vector. The dot score is the dot product. Cosine divides it by both lengths. And for Euclidean, the squared distance is the sum of the two squared lengths, minus two times the dot product. We use the negative, so higher is better for all three."),
        CODE("Metrics.java", [47, 52], "Compare the top ten lists", [[48, 50], [51, 51]],
             "The test. For each query, we take the top ten results under each score, and count how many results two scores share. Out of ten. We do this for a hundred queries over two thousand vectors, and average."),
        BARS("Shared top-10 results, different lengths", [dict(caption="average overlap, out of 10", items=[["cosine and dot", 1.8], ["cosine and Euclidean", 3.3], ["dot and Euclidean", 0.1]])],
             "With vectors of different lengths, the lists barely agree. Cosine and dot share one point eight results of ten. Cosine and Euclidean share three point three. And dot and Euclidean share one tenth of a result. They are asking different questions.",
             max=10, fmt="{:.1f}", tones=["bad", "warn", "bad"]),
        OUT("Real output from this run",
            "And the real output. On the second line, we made every vector the same length, one. Now all three scores agree on all ten results, every time. That is not luck. When lengths are equal, the squared Euclidean distance is two minus two times the cosine, and the dot product equals the cosine. So the order is the same."),
        BUL("What to take from this", ["Different lengths: the scores disagree", "All length 1: all three give the same order", "Normalize, then use dot product: it is the fastest", "Check which one your embedding model expects"],
            "So what should you do? If your vectors have different lengths, the scores disagree, so pick on purpose. If you normalize every vector to length one, all three give the same order, and you can use the dot product, which is the cheapest. And check the documentation of your embedding model, because it says which one it was built for. Our vectors are random, so this shows the maths, not a real model."),
        ST("Takeaway", "Normalize, and the argument goes away.",
           "So normalize your vectors, and the argument goes away. That finishes the measured series for this batch. Thanks for watching, and see you in the next video."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
