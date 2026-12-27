"""One-off: writes video.yaml for 040-042. After this, edit the yaml files directly."""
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
V["040-training-loop"] = dict(
    id="040-training-loop", title="Train a Tiny Language Model in Java: The Training Loop",
    description=("A language model learns by guessing the next character, measuring how wrong it was with cross-entropy, and nudging its numbers with gradient descent. "
                 "This video trains the smallest possible version in Java: a table of scores for what follows each character, trained on one 44-character sentence. The loss falls from 2.485, the cost of guessing, to 0.834.\n\n"
                 "Caveats: this model only looks at the previous character, and it is memorizing one sentence, not learning language. After 400 steps it is still improving.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/040-training-loop."),
    tags=["training loop", "language model", "cross-entropy", "gradient descent", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="A *TINY LLM* LEARNS", thumbnail_sub="The training loop in Java", main_class="TrainLoop",
    expect=["epoch   0  loss 2.485", "epoch 400  loss 0.834"],
    scenes=[
        H("Watch a *tiny language model* go from *guessing* to *knowing*.",
          "Watch a tiny language model go from guessing to knowing. This is the training loop, in Java, using the loss and the gradient from the last two videos.",
          "Mini LLM in Java, part 4"),
        FLOW("One training epoch", [N("Predict", "scores, then softmax"), N("Loss", "minus log of the right char", "warn"), N("Gradient", "predicted minus truth", "bad"), N("Update", "small step downhill", "good")],
             "Each round of training has four steps. Predict, by turning scores into probabilities with softmax. Measure the loss, which is minus the log of the probability of the right next character. Compute the gradient, which is the predicted probability minus the truth. And update the scores with a small step downhill."),
        CODE("TrainLoop.java", [23, 35], "Predict, measure, collect gradients", [[24, 31], [32, 34]],
             "Here is the first half. For each pair of neighbor characters, we look up the scores for the previous character, turn them into probabilities, add the loss for the character that really came next, and add up the gradient, which is p minus one for the right character."),
        CODE("TrainLoop.java", [36, 42], "Update, then repeat", [[39, 41]],
             "And here is the update. After going through the whole text, we move every score a small step against its gradient. Then we do it again, four hundred times."),
        OUT("Real output from this run",
            "Here is the real output. There are twelve different characters, so guessing at random costs the natural log of twelve, two point four eight five. After ten rounds the loss is two point two, after a hundred it is one point one nine, and after four hundred, zero point eight three four. At the bottom, after the letter c, the model now gives the letter a eighty six percent, because in this text, c is always followed by a."),
        BUL("Honest notes", ["It only sees the previous character", "One 44-character sentence: it memorizes", "Still improving after 400 steps", "Real models see long context, with many layers"],
            "Honest notes. This model only sees the previous character. It was trained on one short sentence, so it is memorizing, not learning language. It is also still improving after four hundred steps. Real models see long context, and have many layers. But the loop is the same one."),
        ST("Takeaway", "Predict. Measure. Step. Repeat.",
           "So training is a loop. Predict, measure, step, repeat. Next, how words become numbers a model can learn from, with the embedding layer."),
    ])
V["041-embedding-layer"] = dict(
    id="041-embedding-layer", title="Is an Embedding Layer Just a Lookup Table? Java Demo",
    description=("An embedding layer turns a token id into a vector. Mathematically it is a one-hot vector multiplied by a matrix, but that multiplication just picks out one row. "
                 "This video shows in Java that both give the same answer, counts the work each would take, and shows that one training update changes only the row of the token that was used.\n\n"
                 "Caveat: the numbers here are random. In a real model the rows are learned during training, and real vocabularies and vectors are much bigger.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/041-embedding-layer."),
    tags=["embedding layer", "embeddings", "one-hot", "language model", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="EMBEDDING = *LOOKUP TABLE?*", thumbnail_sub="Embedding layer in Java", main_class="Embedding",
    expect=["one-hot x matrix == row lookup: true", "rows changed by one update: [3]"],
    scenes=[
        H("An embedding layer sounds fancy. It is *a table of rows*.",
          "An embedding layer sounds fancy. It is a table of rows. Let us prove it in Java.",
          "Mini LLM in Java, part 5"),
        BUL("The idea", ["Each token has an id", "The table has one row of numbers per token", "Token in, its row out", "Rows start random, training improves them"],
            "Here is the idea. Every token has an id. The embedding table has one row of numbers for each token. Give it a token, and you get its row. The rows start out random, and training improves them."),
        CODE("Embedding.java", [11, 18], "One-hot times matrix, or just a lookup", [[13, 15], [16, 18]],
             "Here are two ways to get the same thing. First, a one hot vector, with a one at the token and zeros everywhere else, multiplied by the matrix. Second, just take the row. We check whether the two answers are equal."),
        CODE("Embedding.java", [27, 34], "A training update touches one row", [[30, 30], [31, 34]],
             "Now a training update. We move only the row of the token we used, and then check which rows of the table changed."),
        OUT("Real output from this run",
            "Here is the real output. The one hot multiplication and the row lookup are equal. The multiplication takes twenty four multiplications for this tiny table, while the lookup only copies four numbers. With fifty thousand tokens and four thousand ninety six dimensions, the multiplication would be over two hundred million multiplications for every token. And one update changed only row three, the row we used."),
        BUL("Honest notes", ["Random numbers here, learned in real models", "Real code does the lookup, not the matmul", "Real tables are far bigger", "Same table can be reused at the output"],
            "Honest notes. The numbers here are random, and in a real model they are learned. Real code does the lookup, never the one hot multiplication. And the tables are much bigger. In some models, the same table is also reused at the output."),
        ST("Takeaway", "Embedding = a learned lookup table.",
           "So an embedding is a learned lookup table. Next, a problem it leaves open. Where does the word order come from?"),
    ])
V["042-positional-encoding"] = dict(
    id="042-positional-encoding", title="Positional Encoding in Java: Why Word Order Needs Help",
    description=("Attention looks at all words at once, so on its own it cannot tell which word came first. The original Transformer paper added a position signal built from sines and cosines. "
                 "This video builds it in Java, shows that without it a word looks identical at any position, and shows that nearby positions are more similar than far-away ones.\n\n"
                 "Caveats: this is the sinusoidal version from the 2017 paper, and many newer models use other methods such as rotary or learned positions. Our similarity numbers use 64 dimensions and one example.\n\n"
                 "Source: Vaswani et al., Attention Is All You Need, arXiv 1706.03762 (June 2017), section 3.5: https://arxiv.org/abs/1706.03762\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/042-positional-encoding."),
    tags=["positional encoding", "transformer", "attention", "sine cosine", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="WORD ORDER *NEEDS HELP*", thumbnail_sub="Positional encoding in Java", main_class="PosEnc",
    expect=["no positions: dog looks the same first or last: true", "with positions: dog looks the same first or last: false"],
    scenes=[
        H("Dog bites man. Man bites dog. *Attention can't tell the difference.*",
          "Dog bites man. Man bites dog. On its own, attention cannot tell the difference. Here is the fix, in Java.",
          "Mini LLM in Java, part 6"),
        BUL("The problem", ["Attention compares all words at once", "Nothing says which word came first", "Same words, shuffled: same inputs", "We must add position to each word"],
            "Here is the problem. Attention compares all the words at once. Nothing in it says which word came first. If we only feed in word vectors, a word looks the same wherever it sits. So we have to add position information to each word."),
        CODE("PosEnc.java", [4, 12], "A position as sines and cosines", [[6, 9]],
             "The original Transformer paper used sines and cosines. For each pair of dimensions, we compute an angle from the position, using a different wavelength for each pair, and then store its sine and its cosine. Every position gets its own pattern, and the result is added to the word vector."),
        CODE("PosEnc.java", [29, 37], "Does dog look the same, first or last?", [[30, 33]],
             "Now the test. In dog bites man, dog is first. In man bites dog, it is last. We compare what the model would see for dog in both spots, first without positions, then with them."),
        OUT("Real output from this run",
            "Here is the real output. Without positions, dog looks exactly the same, first or last. With positions, it looks different. Below, you can see the first positions of a four dimensional encoding. And a similarity score for position zero against positions one, ten and fifty, with sixty four dimensions. Nearby positions are more similar than far away ones, in this example."),
        BUL("Honest notes", ["This is the 2017 sinusoidal version", "Newer models often use rotary or learned positions", "One example, 64 dimensions", "Added to the word vector, then attention runs"],
            "Honest notes. This is the sinusoidal version from the twenty seventeen paper. Many newer models use other methods, like rotary or learned positions. Our similarity numbers are from one example. In all of these, the position information goes into the model before attention runs."),
        ST("Takeaway", "Words plus positions. Then attention.",
           "So the model sees the word, plus its position, and then attention runs. Next, we put attention, and the rest, into a complete transformer block."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
