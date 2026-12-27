"""One-off: writes video.yaml for 028-030. After this, edit the yaml files directly."""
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
V = {}
V["028-ngram-model"] = dict(
    id="028-ngram-model", title="N-gram Language Models: Predicting the Next Word by Counting (Java)",
    description=("Before neural networks, predicting the next word meant counting which words followed which. This video builds an n-gram text generator in Java "
                 "and shows what happens as the context grows from 0 to 3 words.\n\n"
                 "History: in 1913 Andrey Markov counted vowels and consonants in Pushkin's Eugene Onegin, and in 1948 Claude Shannon generated text from letter and word statistics. "
                 "Article: https://spectrum.ieee.org/andrey-markov-and-claude-shannon-built-the-first-language-generation-models\n\n"
                 "The training text is about 100 words we wrote ourselves, so the output is tiny-scale on purpose.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/028-ngram-model."),
    tags=["n-gram", "language model", "Markov chain", "Shannon", "history of AI", "Java", "How we got here"], category_id="28", playlist=HOW,
    thumbnail_text="*COUNTING* THE NEXT WORD", thumbnail_sub="N-gram model in Java", main_class="NgramModel",
    expect=["order 3: code and the team fixes the bug the bug is small and", "copied 4-word runs: 9 of 9"],
    scenes=[
        H("Before neural networks, predicting the next word meant *counting*. Here is the whole idea in *Java*.",
          "Before neural networks, predicting the next word meant counting. Here is the whole idea, in Java.",
          "How we got here: n-grams"),
        BUL("The history", ["1913: Markov counts letters in Eugene Onegin", "He counted vowels and consonants: 43% vowels", "1948: Shannon generates text from letter and word statistics", "His word-based text was the most English-like"],
            "The idea is old. In nineteen thirteen, Andrey Markov took the first twenty thousand letters of Pushkin's Eugene Onegin, and counted vowels and consonants. About forty three percent were vowels. And a letter depended partly on the one before it. In nineteen forty eight, Claude Shannon built on this. He generated text from letter statistics, and from word statistics. The word based text was the most English like."),
        FLOW("An n-gram generator", [N("Training text", "a few lines of words"), N("Count", "which words follow each context"), N("Pick", "one of them at random", "warn"), N("Append", "then repeat", "good")],
             "The method is just counting. Read the training text. For every context, which is the last few words, remember which words came next. To write, take the current context, pick one of the words that followed it at random, add it, and repeat. The number of words in the context is the order.",
             loop=True, loop_label="until 12 words"),
        CODE("NgramModel.java", [12, 18], "Count what follows each context", [[13, 15], [16, 17]],
             "Here is the counting. For each position in the text, the context is the previous few words, as many as the order says. We save the word that came next, in a list for that context. A word that appears often after a context appears often in its list."),
        CODE("NgramModel.java", [22, 28], "Pick the next word", [[23, 24], [25, 27]],
             "To generate, we look at the last few words. We get the list of words that followed this context in the training text. Then we pick one from the list at random, and add it. If the context never appeared, we stop."),
        BARS("How much was copied from the training text", [dict(caption="4-word runs found in the text, out of 9", items=[["order 0", 0], ["order 1", 4], ["order 2", 6], ["order 3", 9]])],
             "Now the interesting part. We generated twelve words at each order, and counted how many four word runs also appear in the training text. Order zero, which is random words, copies nothing. Order one copies four of nine. Order two, six. And order three copies all nine. It is just repeating the training text.",
             max=9, fmt="{:.0f}", tones=["bad", "warn", "warn", "good"]),
        OUT("Real output from this run",
            "Here is the real output. Order zero is random words. Order one starts to look like the text, but it loops, team ships the team ships. Order two reads better. And order three reads like real sentences, because it is replaying the training text. With a text this small, a longer context means copying."),
        BUL("What to take from this", ["Longer context: more fluent, more copying", "Unseen context: the model has nothing to say", "Our text: about 100 words we wrote", "Modern models learn patterns instead of counting"],
            "So there is a trade. A longer context gives more fluent text, but more copying. And a context the model has never seen gives it nothing to say. Our training text is only about a hundred words, so this is the idea at tiny scale. Modern language models also predict the next word, but they learn patterns instead of counting exact contexts."),
        ST("Takeaway", "Next: search before embeddings.",
           "That is where we start. Next, how search worked before embeddings, with an idea from nineteen seventy two. TF IDF."),
    ])
V["029-tfidf-search"] = dict(
    id="029-tfidf-search", title="TF-IDF (1972): How Search Worked Before Embeddings, in Java",
    description=("Before embeddings, search ranked documents by the words they share with your query. This video builds TF-IDF search in Java, shows why it beats plain word counts, "
                 "and shows the problem it cannot solve: different words with the same meaning.\n\n"
                 "History: Karen Spärck Jones proposed inverse document frequency in 1972, in the Journal of Documentation 28, pages 11-21. "
                 "Its theoretical explanation came later. Reference list: https://www.staff.city.ac.uk/~sbrp622/idf.html\n\n"
                 "The six documents are tiny sentences we wrote.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/029-tfidf-search."),
    tags=["TF-IDF", "search", "information retrieval", "Spärck Jones", "history of AI", "Java", "How we got here"], category_id="28", playlist=HOW,
    thumbnail_text="*TF-IDF* SEARCH", thumbnail_sub="The 1972 idea, in Java", main_class="TfIdf",
    expect=["tf-idf  doc0=2.9 doc2=2.2", "tf-idf  doc3=1.8"],
    scenes=[
        H("Search engines once ranked by *counting words*. One *1972 idea* made that work far better.",
          "Search engines once ranked by counting words. One idea from nineteen seventy two made that work far better. Here it is in Java.",
          "How we got here: TF-IDF"),
        BUL("The idea", ["Karen Spärck Jones, 1972", "Journal of Documentation, volume 28", "Rare words tell you more than common words", "The theory behind it came later"],
            "In nineteen seventy two, Karen Spärck Jones published a paper in the Journal of Documentation about term specificity. It proposed the weighting we now call inverse document frequency. The intuition is that a word found in only a few documents tells you more than a word found everywhere. The theoretical explanation of why it works came later, in the following years."),
        FLOW("TF-IDF score", [N("Term frequency", "how often the word is in the document"), N("Inverse document frequency", "log of documents over documents with the word", "warn"), N("Multiply", "per query word"), N("Add up", "rank the documents", "good")],
             "Here is the score. For each query word, take the term frequency, which is how many times it appears in the document. Multiply it by the inverse document frequency, which is the log of the number of documents divided by the number that contain the word. Add this up over the query words, and rank the documents."),
        CODE("TfIdf.java", [16, 22], "Inverse document frequency", [[17, 20], [21, 21]],
             "Here is the weight. We count how many documents contain the word. Then the weight is the log of the number of documents, divided by that count. A word in every document gets the log of one, which is zero."),
        CODE("TfIdf.java", [28, 34], "Score every document", [[29, 31], [32, 32]],
             "For each query word and each document, we count the word in the document. The raw score just adds the counts. The weighted score multiplies each count by the word's weight."),
        BARS("Ranking for: the java compiler", [dict(caption="plain counts", items=[["doc 0, compiler", 5], ["doc 1, cat and dog", 4], ["doc 2, java", 3]]),
             dict(caption="TF-IDF", items=[["doc 0, compiler", 2.9], ["doc 1, cat and dog", 0], ["doc 2, java", 2.2]])],
             "Here is the effect. With plain counts, the document about a cat and a dog scores four, just because it says the so often. With TF IDF, it scores zero, because the word the is in all six documents. The two documents about Java keep their scores, two point nine and two point two.",
             max=5, fmt="{:.1f}", tones=["warn", "good"]),
        OUT("Real output from this run",
            "And the real output. For the query the java compiler, plain counts rank the cat and dog document second. TF IDF keeps only the two Java documents. But look at the second query, automobile repair. Only document three matches, through the word repair. Document four, the mechanic fixing the car engine, is about the same thing, but shares no word with the query, so it is never found."),
        ST("The catch", "Same meaning, different words: no match.",
           "That is the catch. This kind of search only matches exact words. A query about an automobile cannot find a document about a car. The fix is to compare meanings, not words. That is what embeddings do, and the next video shows how a computer can start to learn such meanings."),
        ST("Takeaway", "Next: word vectors.",
           "So TF IDF is a great step up from counting, and ideas from it still appear in many search tools. Next, word vectors."),
    ])
V["030-word-vectors"] = dict(
    id="030-word-vectors", title="Word Vectors Explained: From One-Hot to Embeddings (Java Demo)",
    description=("Computers once treated every word as a separate symbol, so car and automobile were completely unrelated. This video shows how counting neighbouring words gives similar words similar vectors, in plain Java.\n\n"
                 "This is a simple counting method on a tiny made-up text, not word2vec. word2vec (Mikolov, Chen, Corrado and Dean, Google, January 2013) learns vectors with a neural network, and the paper reports "
                 "learning from a 1.6 billion word data set in less than a day: https://arxiv.org/abs/1301.3781\n\n"
                 "Code: see the repository linked on the channel page, folder videos/030-word-vectors."),
    tags=["word vectors", "embeddings", "word2vec", "cosine similarity", "history of AI", "Java", "How we got here"], category_id="28", playlist=HOW,
    thumbnail_text="*CAR* = *AUTOMOBILE*?", thumbnail_sub="Word vectors in Java", main_class="WordVectors",
    expect=["car        automobile context 1.00, one-hot 0.00", "car        dog        context 0.80, one-hot 0.00"],
    scenes=[
        H("To a computer, *car* and *automobile* were *completely unrelated*. Counting neighbours fixes that.",
          "To a computer, car and automobile were completely unrelated. Counting neighbours fixes that. Here it is in Java.",
          "How we got here: word vectors"),
        BUL("The old way: one-hot", ["Each word gets its own slot", "car = slot 5, automobile = slot 9", "Cosine similarity of any two words: 0", "No way to say car is like automobile"],
            "The old way is called one hot. Every word gets its own slot in a long list of zeros, with a single one. Car is slot five, automobile is slot nine. The cosine similarity of any two different words is exactly zero. So the computer has no way to say that car is like automobile."),
        FLOW("Context vectors", [N("Sentences", "twelve short ones"), N("Window of 2", "words near each word"), N("Count neighbours", "one row per word"), N("Cosine", "compare two rows", "good")],
             "Here is a better idea, an old one in linguistics. Words that appear in similar contexts have similar meanings. So for each word, we look at the two words on each side, and count its neighbours. That list of counts is the word's vector. Then we compare two words with cosine similarity, the same measure we used in the semantic cache video."),
        CODE("WordVectors.java", [24, 34], "Count the neighbours", [[25, 26], [27, 31]],
             "In code, we go through each sentence, and each word in it. For every word within two positions, on either side, we add one to that neighbour's count, in this word's row. When we are done, every word has a row of counts."),
        BARS("Cosine similarity of context vectors", [dict(caption="1 means identical contexts", items=[["car and automobile", 1.00], ["dog and cat", 0.87], ["car and dog", 0.80], ["car and repair", 0.20]])],
             "Here are the results. Car and automobile score one point zero zero, because they appear in the same contexts. Dog and cat score point eight seven. But car and dog score point eight, which is too high. And car and repair, point two.",
             max=1, fmt="{:.2f}", tones=["good", "good", "warn", "bad"]),
        OUT("Real output from this run",
            "And the real output, with one hot for comparison. Car and automobile are one point zero zero with context vectors, and zero with one hot. That is the improvement. But car and dog at point eight zero shows the weakness. In a tiny text, common words like the, has, and new dominate the counts, so unrelated words look similar."),
        BUL("From counting to word2vec", ["Our method: counts on 12 sentences", "word2vec: a small neural network learns the vectors", "Google researchers, January 2013", "Paper reports 1.6 billion words in under a day"],
            "So how did this grow up? In January twenty thirteen, researchers at Google, Tomas Mikolov and colleagues, published word two vec. It learns word vectors with a small neural network, instead of counting. Their paper reports learning from a one point six billion word data set in less than a day. Our version is only a sketch of the idea, on twelve sentences."),
        ST("Takeaway", "Similar contexts, similar meaning.",
           "So words that live in similar contexts get similar vectors. That is the seed of embeddings. Next, how models learned to remember a whole sentence, and why attention was needed."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
