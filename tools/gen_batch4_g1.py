"""One-off: writes video.yaml for 037-039. After this, edit the yaml files directly."""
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
V["037-matrix-multiply"] = dict(
    id="037-matrix-multiply", title="Does Loop Order Change Matrix Multiply Speed? Measured in Java",
    description=("Every neural network is mostly matrix multiplication. This video multiplies two 400 by 400 matrices in Java with two loop orders that give the same answer, and times both. "
                 "The second order walks memory in a straight line, which computers handle much faster.\n\n"
                 "Caveat: the timings on screen come from one run on one machine, so your numbers will differ. The order of the results usually holds, but measure on your own computer. This is plain loops, not a tuned library.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/037-matrix-multiply."),
    tags=["matrix multiplication", "performance", "cache", "neural networks", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="SAME MATH, *MUCH SLOWER?*", thumbnail_sub="Matrix multiply in Java", main_class="MatMul",
    expect=["same result: true"],
    scenes=[
        H("Same math. Same answer. One version is *much slower*.",
          "Same math, same answer, and one version is much slower. This is the first video in a series where we build a tiny language model in Java, and we start with the operation that does most of the work.",
          "Mini LLM in Java, part 1"),
        BUL("Why start here", ["A neural network is mostly matrix multiplies", "A language model does them billions of times", "Loop order changes memory access", "Same result, different speed"],
            "Why start here? A neural network is mostly matrix multiplications. A language model does them billions of times, so even small speed differences matter. In Java, the order of the loops changes how the computer walks through memory, and that changes the speed, without changing the result."),
        CODE("MatMul.java", [4, 11], "Order one: i, j, k", [[7, 9]],
             "Here is the textbook version. For each row of a, and each column of b, it adds up a times b over k. The inner loop reads b of k, j. That means it jumps down a column, from one row array to the next, on every step."),
        CODE("MatMul.java", [13, 22], "Order two: i, k, j", [[15, 16], [18, 19]],
             "Here is the same math with the loops reordered. We take one value of a, and add it times a whole row of b into a whole row of c. The inner loop now moves along a row, one neighbor after another. Memory caches love that."),
        OUT("Real output from this run",
            "First, we check that both orders give the same answer. They do. Then we time both, and take the best of four runs. The numbers on screen are from this run. On most computers, the second order wins clearly, and the gap grows as the matrices get bigger."),
        BUL("Honest notes", ["One run, one machine: measure yours", "Plain loops, not a tuned library", "Real GPUs and libraries tile the work", "The idea: access memory in order"],
            "Honest notes. These timings are one run on one machine, so measure on yours. This is plain loops, and real libraries and GPUs do much smarter tricks, like working on small tiles. The lesson is simple. Access memory in order."),
        ST("Takeaway", "Next: how a model learns. Gradient descent.",
           "So loop order matters, even when the math is identical. Next in the series, how a model learns, with gradient descent."),
    ])
V["038-gradient-descent"] = dict(
    id="038-gradient-descent", title="Gradient Descent in Java: When the Learning Rate Is Too Big",
    description=("Gradient descent is how a model learns: measure the error, find which way each number should move, and take a small step. "
                 "This video fits a line to five points in Java with three learning rates. A small one is slow, a good one lands on the answer, and a big one blows up.\n\n"
                 "Caveat: this is a two-number toy. Real models have billions of numbers and use extra tricks such as momentum and learning-rate schedules, and the safe learning rate depends on the problem.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/038-gradient-descent."),
    tags=["gradient descent", "learning rate", "machine learning", "optimization", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="LEARNING RATE *TOO BIG*", thumbnail_sub="Gradient descent in Java", main_class="GradientDescent",
    expect=["lr 0.05 after 100 steps: w=2.005 b=0.9872", "lr 0.20 after 100 steps"],
    scenes=[
        H("How does a model *learn*? It takes *small steps downhill*.",
          "How does a model learn? It measures its error, and takes a small step downhill. Here it is in Java, and what happens when the step is too big.",
          "Mini LLM in Java, part 2"),
        FLOW("One step of learning", [N("Predict", "w times x plus b"), N("Error", "how far off", "warn"), N("Gradient", "which way to move", "bad"), N("Step", "move a little", "good")],
             "One step of learning has four parts. Predict, with w times x plus b. Measure the error. Compute the gradient, which says which way each number should move to reduce the error. Then take a small step in that direction. The size of the step is the learning rate."),
        CODE("GradientDescent.java", [14, 25], "The training loop", [[17, 22], [23, 24]],
             "Here is the loop. For each point, we compute the error, and add up how much it pushes w and b. Then we move w and b a little in the opposite direction, scaled by the learning rate. That is all of gradient descent."),
        OUT("Real output from this run",
            "We fit a line to five points that follow y equals two x plus one. With a learning rate of point zero one, after a hundred steps we are close, but still slow. With point zero five, we land almost exactly on two and one. With point two, each step overshoots further than the last, and the numbers explode to ten to the power of twenty two."),
        BUL("What went wrong at 0.20", ["Each step overshot the bottom", "The error grew every step", "Steps got bigger, not smaller", "Too small is slow, too big diverges"],
            "Why did point two blow up? Each step overshot the bottom of the valley, and landed higher on the other side. So the next gradient was even bigger, and so was the next step. Too small a learning rate is slow. Too big, and it diverges."),
        BUL("Honest notes", ["Two numbers here, billions in real models", "Real training adds momentum and schedules", "Safe learning rate depends on the problem", "Watch the loss: if it grows, lower the rate"],
            "Honest notes. We trained two numbers. Real models have billions, and real training adds tricks like momentum and learning rate schedules. The safe learning rate depends on the problem. The practical rule is to watch the loss, and if it grows, lower the rate."),
        ST("Takeaway", "Small steps. Watch the loss.",
           "So take small steps, and watch the loss. Next, what that loss should be for a language model, cross entropy."),
    ])
V["039-cross-entropy"] = dict(
    id="039-cross-entropy", title="Why Do Language Models Train on Cross-Entropy, Not Squared Error?",
    description=("Language models predict a probability for every possible next word, and the loss is minus the log of the probability they gave to the right one. "
                 "This video compares cross-entropy with squared error in Java and shows the gradient for a softmax output: simply the predicted probability minus the truth.\n\n"
                 "Caveat: three classes and made-up scores. A real vocabulary has tens of thousands of options, but the formulas are the same.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/039-cross-entropy."),
    tags=["cross-entropy", "loss function", "softmax", "language model", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="*CONFIDENT* AND *WRONG*", thumbnail_sub="Cross-entropy in Java", main_class="CrossEntropy",
    expect=["p=0.01  cross-entropy 4.605  squared 0.980", "answer 2: loss 3.349"],
    scenes=[
        H("A model that is *confident and wrong* should be punished *hard*.",
          "A model that is confident and wrong should be punished hard. Cross entropy does exactly that. Let us see it in Java.",
          "Mini LLM in Java, part 3"),
        BUL("The idea", ["The model gives a probability to every word", "Loss = minus log of the right word's probability", "Right and sure: loss near 0", "Wrong and sure: loss grows fast"],
            "The idea is simple. The model gives a probability to every possible word. The loss is minus the log of the probability it gave to the right word. If it gave the right word a high probability, the loss is near zero. If it gave the right word a tiny probability, the loss grows fast."),
        CODE("CrossEntropy.java", [14, 22], "Cross-entropy next to squared error", [[17, 22]],
             "Here we try four probabilities for the right answer, and compute two losses. Cross entropy is minus the log of p. Squared error is one minus p, squared."),
        OUT("Real output from this run",
            "Here is the real output. When the model gives the right answer ninety percent, both losses are small. But when it gives only one percent, squared error is at most about one, while cross entropy is four point six, and keeps growing as the probability gets closer to zero. That strong push is what we want when the model is confidently wrong. The lines below show a softmax over three scores. If the right answer was the third one, the loss is three point three four nine."),
        CODE("CrossEntropy.java", [26, 32], "The gradient is p minus truth", [[28, 31]],
             "And here is the nice part. With softmax and cross entropy, the gradient for each score is just the predicted probability, minus one for the right answer, or minus zero for the others. For the third answer, the gradient is minus point nine six five on the right one, which pushes its score up strongly."),
        BUL("Honest notes", ["Three classes here, tens of thousands in real models", "Made-up scores", "Cross-entropy is the standard loss for next-word prediction", "Other losses exist for other tasks"],
            "Honest notes. We used three classes and made up scores. A real vocabulary has tens of thousands of options, but the formulas are the same. Cross entropy is the standard loss for next word prediction. Other tasks, like predicting a number, use other losses."),
        ST("Takeaway", "Next: a training loop that learns from real text.",
           "So cross entropy punishes confident mistakes, and gives a clean gradient. Next, we put it all together in a training loop that learns from text."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
