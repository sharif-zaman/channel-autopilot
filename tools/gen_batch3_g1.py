"""One-off: writes video.yaml for 025-027. After this, edit the yaml files directly."""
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
V["025-eliza"] = dict(
    id="025-eliza", title="ELIZA (1966): How the First Chatbot Worked, Rebuilt in Java",
    description=("In 1966 Joseph Weizenbaum at MIT described ELIZA, a program that answers in a conversation using keywords and templates. "
                 "This video rebuilds the idea in about 40 lines of Java: keyword rules, pronoun swapping, and stock replies.\n\n"
                 "The Java is a small rebuild of the idea, not Weizenbaum's original code.\n\n"
                 "Source: J. Weizenbaum, ELIZA - A Computer Program For the Study of Natural Language Communication Between Man and Machine, "
                 "Communications of the ACM 9(1), January 1966: https://courses.cs.umbc.edu/331/papers/eliza.html\n\n"
                 "Code: see the repository linked on the channel page, folder videos/025-eliza."),
    tags=["ELIZA", "history of AI", "chatbot", "Weizenbaum", "Java", "How we got here"], category_id="28", playlist=HOW,
    thumbnail_text="THE *1966* CHATBOT", thumbnail_sub="ELIZA rebuilt in Java", main_class="Eliza",
    expect=["eliza: How long have you been tired of your job?", "eliza: Would it really help you to get rest?"],
    scenes=[
        H("In *1966*, a chatbot at MIT held conversations with *no understanding at all*.",
          "In nineteen sixty six, a chatbot at MIT held conversations with no understanding at all. Here is its trick, rebuilt in Java.",
          "How we got here: ELIZA"),
        BUL("ELIZA in 1966", ["Joseph Weizenbaum, MIT", "Paper in Communications of the ACM, Jan 1966", "Best known script: a Rogerian therapist", "Our Java: a small rebuild, not his code"],
            "ELIZA was written by Joseph Weizenbaum at MIT, and described in the Communications of the ACM in January nineteen sixty six. Its best known script made it answer like a Rogerian psychotherapist. Weizenbaum explained that this setting works because a therapist can seem to know very little about the world, and still sound natural. What we build here is a small rebuild of the idea in Java. It is not his original code."),
        FLOW("How one reply is made", [N("Your sentence", "lowercase, no punctuation"), N("Find a keyword", "a pattern that matches"), N("Split it", "capture the useful part"),
             N("Swap pronouns", "my becomes your"), N("Fill a template", "or say: Please go on", "good")],
             "Here is the trick. Take the sentence. Look for a keyword, using a pattern. If one matches, split the sentence, and keep the useful part. Swap the pronouns, so my becomes your, and I becomes you. Then drop that part into a reply template. And if no keyword matches, give a stock reply."),
        CODE("Eliza.java", [6, 15], "Keyword rules and templates", [[6, 8], [9, 11], [12, 14]],
             "Here are the rules. The first rule looks for I need, and captures what comes after. It has two reply templates. The second rule looks for I am. And the third looks for the word my, and captures the next word."),
        CODE("Eliza.java", [16, 26], "Swapping the pronouns", [[16, 17], [20, 25]],
             "Below the rules is the pronoun table. My becomes your, me becomes you, I becomes you, and am becomes are. The reflect method goes through the captured words, and swaps every word found in that table."),
        CODE("Eliza.java", [28, 39], "Try each rule in order", [[29, 29], [30, 32], [33, 35], [38, 38]],
             "To answer, we clean the sentence. Then we try each rule. If a pattern matches, we pick the next template for that rule, so replies change. We swap the pronouns in the captured part, and fill in the template. If nothing matches, we return, please go on."),
        OUT("Real output from this run",
            "And the real conversation. I need a vacation becomes, why do you need a vacation. In the second line, my became your. My sister never listens only triggers the rule for the word my, so it answers about the sister. The weather has no keyword, so we get, please go on. And the second time the I need rule fires, it uses its second template."),
        ST("What it shows", "Patterns and templates. No meaning.",
           "That is the whole trick. Patterns and templates, with no meaning behind them. Modern language models work very differently, because they learn from huge amounts of text. But ELIZA is a good reminder that sounding natural and understanding are two different things."),
        ST("Takeaway", "Next: 1958, a machine that learned.",
           "Next, we go back further, to nineteen fifty eight, and a machine that was said to learn. The perceptron."),
    ])
V["026-perceptron"] = dict(
    id="026-perceptron", title="The Perceptron (1958): The First Learning Machine, in Java",
    description=("In 1958 Frank Rosenblatt's perceptron made newspaper headlines as a machine that learns. This video rebuilds a single perceptron in Java, "
                 "trains it on AND and OR, and shows why it can never learn XOR.\n\n"
                 "Sources: Cornell Chronicle, on Rosenblatt and the July 1958 demonstration (IBM 704, Office of Naval Research): https://news.cornell.edu/node/313946 . "
                 "Book: M. Minsky and S. Papert, Perceptrons, 1969. How much that book changed the field is still debated.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/026-perceptron."),
    tags=["perceptron", "Rosenblatt", "neural network", "XOR", "history of AI", "Java", "How we got here"], category_id="28", playlist=HOW,
    thumbnail_text="THE *1958* LEARNING MACHINE", thumbnail_sub="Perceptron in Java", main_class="Perceptron",
    expect=["AND: all 4 right after 5 epochs", "XOR: never all 4 right in 1000 epochs (best 2 of 4)"],
    scenes=[
        H("In *1958*, the New York Times said a Navy device *learns by doing*. Here is its core idea in *Java*.",
          "In nineteen fifty eight, the New York Times said a Navy device learns by doing. Here is the core idea of that machine, in Java.",
          "How we got here: the perceptron"),
        BUL("The 1958 perceptron", ["Frank Rosenblatt, Cornell Aeronautical Laboratory", "Shown in July 1958, US Office of Naval Research", "The demo ran on an IBM 704 computer", "After 50 trials, it told left-marked cards from right-marked"],
            "The perceptron was the work of Frank Rosenblatt, a psychologist and engineer at the Cornell Aeronautical Laboratory in Buffalo. In July nineteen fifty eight, the US Office of Naval Research showed it. The first demonstration was a program on an IBM seven oh four computer, fed with punch cards. After fifty trials, it had learned to tell cards marked on the left from cards marked on the right."),
        FLOW("One perceptron", [N("Inputs", "x1 and x2"), N("Weights", "one per input"), N("Add up", "plus a bias"), N("Above zero?", "step function", "warn"), N("Output", "1 or 0", "good")],
             "Here is a perceptron. It takes inputs, multiplies each by a weight, and adds them up, along with a bias. If the total is above zero, it answers one. Otherwise it answers zero. That is all. Learning means finding good weights."),
        CODE("Perceptron.java", [4, 6], "The guess", [[5, 5]],
             "In code, the guess is a single line. Weight one times input one, plus weight two times input two, plus the bias. If it is above zero, the answer is one."),
        CODE("Perceptron.java", [12, 17], "The learning rule", [[13, 13], [14, 16]],
             "The learning rule is just as short. The error is the right answer, minus the guess. Then each weight moves by the error, times its input. And the bias moves by the error. If the guess was right, nothing changes."),
        OUT("Real output from this run",
            "And the real result. AND is learned after five passes over the data. OR, after three. But XOR never works. In a thousand passes, it never got all four answers right. The best it ever managed was two of four."),
        BUL("Why XOR breaks it", ["One perceptron draws one straight line", "AND and OR: a line splits the 1s from the 0s", "XOR: the 1s sit on opposite corners", "No single line can separate them"],
            "Why does XOR fail? A single perceptron draws one straight line through the inputs. For AND and OR, one line can split the ones from the zeros. For XOR, the ones are on opposite corners, and no single line works. In nineteen sixty nine, Minsky and Papert published a book, Perceptrons, that analyzed limits like this. How much it changed the field is still debated by historians."),
        ST("Takeaway", "One neuron, one line. XOR needs more.",
           "So one neuron means one line, and XOR needs more than that. Next, how adding a hidden layer, and a method called backpropagation, solved it."),
    ])
V["027-backprop-xor"] = dict(
    id="027-backprop-xor", title="Backpropagation Explained: Solving XOR With a Tiny Neural Network (Java)",
    description=("A single perceptron cannot learn XOR. A network with a hidden layer, trained with backpropagation, can. This video builds that network in plain Java, "
                 "with the forward pass, the backward pass and the weight update.\n\n"
                 "History: Seppo Linnainmaa published an early form of the method in his 1970 master's thesis. Paul Werbos described it in his 1974 thesis and applied it to neural networks in 1982. "
                 "Rumelhart, Hinton and Williams, Learning representations by back-propagating errors, Nature 323, October 1986, helped make it widely known: https://ui.adsabs.harvard.edu/abs/1986Natur.323..533R/abstract\n\n"
                 "Code: see the repository linked on the channel page, folder videos/027-backprop-xor."),
    tags=["backpropagation", "neural network", "XOR", "history of AI", "Java", "How we got here"], category_id="28", playlist=HOW,
    thumbnail_text="*BACKPROP* SOLVES XOR", thumbnail_sub="A tiny network in Java", main_class="BackpropXor",
    expect=["epoch 10000  loss 0.0012", "0 xor 1 -> 0.98"],
    scenes=[
        H("XOR *broke* the perceptron. A trick called *backpropagation* fixed it. Here it is, in *Java*.",
          "XOR broke the perceptron. A trick called backpropagation fixed it. Here it is, in Java.",
          "How we got here: backpropagation"),
        BUL("A short history", ["1970: Linnainmaa's thesis, an early form", "1974: Werbos describes it in his PhD thesis", "1982: Werbos applies it to neural networks", "1986: Rumelhart, Hinton, Williams, in Nature"],
            "The history has several authors. Seppo Linnainmaa published an early form of the method in his nineteen seventy master's thesis. Paul Werbos described it in his nineteen seventy four PhD thesis, and applied it to neural networks in nineteen eighty two. Then in October nineteen eighty six, a paper in Nature by Rumelhart, Hinton and Williams helped make it widely known."),
        FLOW("One training step", [N("Forward", "inputs to output"), N("Error", "output minus target", "warn"), N("Backward", "blame each weight", "warn"), N("Update", "nudge the weights", "good")],
             "Here is one training step. First, the forward pass. The inputs go through a hidden layer to an output. Then we measure the error, which is the output minus the target. Then the backward pass works out how much each weight is to blame, using the chain rule from calculus. And last, we nudge every weight a little, to reduce the error.",
             loop=True, loop_label="repeat 10,000 times"),
        CODE("BackpropXor.java", [27, 34], "Forward pass", [[28, 33], [34, 34]],
             "The forward pass first. For each of three hidden units, we compute a weighted sum of the inputs, and squash it with a sigmoid, so it lands between zero and one. Then the output unit does the same with the hidden values."),
        CODE("BackpropXor.java", [35, 46], "Backward pass and update", [[35, 37], [38, 45]],
             "Now the backward pass. The output error is multiplied by the slope of the sigmoid. For each hidden unit, the blame is that error passed back through its weight, times its own slope. That is the chain rule. Then every weight moves a little against its blame, by the learning rate, which is point five."),
        BARS("Loss while training", [dict(caption="total squared error", items=[["epoch 0", 1.0874], ["epoch 1000", 0.2631], ["epoch 10000", 0.0012]])],
             "Here is the training. At the start, the total error is about one point one. After a thousand rounds, it is point two six. After ten thousand, it is point zero zero one two.",
             max=1.1, fmt="{:.4f}", tones=["bad", "warn", "good"]),
        OUT("Real output from this run",
            "And the answers. Zero XOR zero gives point zero one. Zero XOR one gives point nine eight. One XOR zero, point nine eight. One XOR one, point zero two. The network learned XOR, which one perceptron could not."),
        BUL("What to remember", ["3 hidden units, sigmoid, learning rate 0.5", "Worked from all 12 random starts we tried", "The same idea trains today's much bigger networks", "Real projects use a library, not hand-written loops"],
            "A few notes. We used three hidden units, a sigmoid, and a learning rate of point five. It worked from all twelve random starting points we tried, though in general, training can get stuck. The same idea, at a much bigger scale, trains today's networks. And real projects use a library, not hand written loops."),
        ST("Takeaway", "A hidden layer plus backprop solved XOR.",
           "So a hidden layer, plus backpropagation, solved XOR. Next, how computers learned to predict the next word, with the n gram language model."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
