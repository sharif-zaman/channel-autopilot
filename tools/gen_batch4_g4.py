"""One-off: writes video.yaml for 046-048. After this, edit the yaml files directly."""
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
V["046-perplexity"] = dict(
    id="046-perplexity", title="What Does Perplexity Mean? Measuring a Language Model in Java",
    description=("Perplexity is the standard score for a language model: e to the power of the average cross-entropy loss. Read it as how many equally likely options the model is torn between at each step. "
                 "This video computes it in Java for a character model: pure guessing scores 13, which is the vocabulary size, the model scores 5.17 on its training text and 6.81 on new text.\n\n"
                 "Caveats: a tiny example with add-one smoothing so unseen pairs are not impossible. Perplexity numbers are only comparable between models that use the same text and the same tokenization, so do not compare our 5.17 with a number reported for a real model.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/046-perplexity."),
    tags=["perplexity", "language model", "evaluation", "cross-entropy", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="WHAT IS *PERPLEXITY?*", thumbnail_sub="Measuring a language model", main_class="Perplexity",
    expect=["random guessing: perplexity 13.00", "model on its training text: perplexity 5.17", "model on new text: perplexity 6.81"],
    scenes=[
        H("How do you give a language model a *score*? Meet *perplexity*.",
          "How do you give a language model a score? One standard answer is perplexity. Here it is in Java, in a few lines.",
          "Mini LLM in Java, part 10"),
        BUL("The idea", ["Take the average cross-entropy loss", "Perplexity = e to the power of that loss", "Read it as: how many equally likely choices", "Lower is better"],
            "Here is the idea. Take the average cross entropy loss from video thirty nine. Perplexity is e raised to that number. You can read it as how many equally likely choices the model is torn between at each step. Lower is better. Random guessing among thirteen characters gives exactly thirteen."),
        CODE("Perplexity.java", [24, 30], "Perplexity of a text", [[26, 28], [29, 29]],
             "Here is the function. For each pair of neighbor characters, we add the minus log of the probability the model gave to the real next character. Then we divide by the count, to get the average loss, and raise e to that power."),
        CODE("Perplexity.java", [8, 16], "Learning the model from counts", [[11, 11], [12, 16]],
             "And here is our model. It counts how often each character follows each other one. It starts every count at one, so a pair we have never seen is unlikely, but not impossible. Without that, new text could get an infinite loss."),
        OUT("Real output from this run",
            "Here is the real output. Random guessing scores thirteen, the number of characters. On its own training text, the model scores five point one seven. On new text it has never seen, it scores six point eight one. Worse, as expected, because the new text has pairs it did not learn."),
        BUL("Honest notes", ["Tiny text, so tiny numbers", "Only compare models with the same text and tokenizer", "Do not compare 5.17 to a real model's score", "Perplexity is not the same as being useful"],
            "Honest notes. This is a tiny example. Perplexity is only comparable between models that use the same text and the same tokenizer, so do not compare our five point one seven with a number reported for a real model. And a low perplexity does not by itself mean a model is useful."),
        ST("Takeaway", "Perplexity: e to the average loss.",
           "So perplexity is e to the average loss, and it tells you how torn the model is. Next, how to save a trained model, and load it back."),
    ])
V["047-save-load-weights"] = dict(
    id="047-save-load-weights", title="Saving and Loading Model Weights in Java",
    description=("A trained model is just numbers in memory until you save them. This video writes a weight matrix to a binary file in Java with a small header, a magic number and the shape, loads it back, and checks that every number is identical. It also shows the loader rejecting a file that is not a weights file.\n\n"
                 "Caveats: this is a simple teaching format, with doubles at 8 bytes each and no version or checksum. Real models use established formats, such as safetensors or GGUF, and often store fewer bits per number, as in video 21.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/047-save-load-weights."),
    tags=["save model", "model weights", "binary file", "DataOutputStream", "Java", "Mini LLM"], category_id="28", playlist=MINI,
    thumbnail_text="SAVE THE *WEIGHTS*", thumbnail_sub="Saving and loading in Java", main_class="SaveLoad",
    expect=["saved 144 numbers, 1164 bytes", "loaded weights equal: true", "bad file rejected: not a weights file"],
    scenes=[
        H("A trained model is just *numbers*. Save them, and it *survives a restart*.",
          "A trained model is just numbers. Save them, and the model survives a restart. Here is how, in Java.",
          "Mini LLM in Java, part 11"),
        FLOW("The file layout", [N("Magic number", "marks our format"), N("Shape", "rows and columns", "warn"), N("Numbers", "8 bytes each, in order", "good"), N("Check on load", "wrong magic: reject", "bad")],
             "Here is the file layout. First, a magic number, which marks the file as ours. Then the shape, the number of rows and columns. Then the numbers themselves, eight bytes each, in order. When loading, we check the magic number first, and reject anything that does not match."),
        CODE("SaveLoad.java", [8, 17], "Save: header, then numbers", [[11, 13], [14, 15]],
             "Saving is short. Write the magic number, then the number of rows and columns. Then write every weight, row by row."),
        CODE("SaveLoad.java", [19, 29], "Load: check, then read", [[22, 23], [24, 27]],
             "Loading does the same in reverse. Read the magic number, and refuse if it is wrong. Then read the shape, make a matrix of that size, and read every number back, in the same order."),
        OUT("Real output from this run",
            "Here is the real output. We saved one hundred forty four numbers, twelve by twelve, in eleven hundred sixty four bytes. That is eight bytes per number, plus a twelve byte header. We loaded them back, and every number is equal. And when we try to load a text file, it is rejected, with the message, not a weights file."),
        BUL("Honest notes", ["Simple teaching format", "No version number or checksum", "Real models: safetensors, GGUF, and others", "Real models often store fewer bits (video 21)"],
            "Honest notes. This is a simple teaching format. It has no version number and no checksum. Real models use established formats, such as safetensors or G G U F, and they often store fewer bits per number, like we saw in video twenty one."),
        ST("Takeaway", "Header, shape, numbers. Check on load.",
           "So save a header, the shape, and the numbers, and check the header on load. Next, we put the whole series together, in one program."),
    ])
V["048-mini-llm-end-to-end"] = dict(
    id="048-mini-llm-end-to-end", title="A Complete Mini LLM in Java: Train, Save, Load, Write",
    description=("This video puts the pieces of the Mini LLM series together in one Java program: train a character model with cross-entropy and gradient descent, report its perplexity, save the weights to a file, load them back, and generate text with a temperature.\n\n"
                 "Honest scope: this model only looks at the previous character and learned from one 44-character sentence, so its writing is gibberish. A real LLM adds token embeddings, many attention blocks, far more data and far more compute, but the loop, the loss and the sampling are the same ideas.\n\n"
                 "Part of the Mini LLM in Java series. Code: see the repository linked on the channel page, folder videos/048-mini-llm-end-to-end."),
    tags=["LLM from scratch", "language model", "training", "Java", "Mini LLM", "AI explained"], category_id="28", playlist=MINI,
    thumbnail_text="A *MINI LLM*, END TO END", thumbnail_sub="Train, save, load, write", main_class="MiniLlm",
    expect=["1. train: perplexity 12.00 -> 2.30", "2. save: 1152 bytes", "3. load: same weights = true"],
    scenes=[
        H("Train it. Save it. Load it. *Make it write.* A *mini LLM* in one Java file.",
          "Train it. Save it. Load it. Make it write. A mini language model, in one Java file, using everything from this series.",
          "Mini LLM in Java, part 12"),
        FLOW("The whole pipeline", [N("Train", "loss + gradient descent"), N("Save", "weights to a file", "warn"), N("Load", "same numbers back", "good"), N("Write", "pick, append, repeat", "bad")],
             "The whole pipeline has four steps. Train, with the loss and gradient descent. Save the weights to a file. Load them back. And write, by picking the next character, appending it, and repeating."),
        CODE("MiniLlm.java", [26, 36], "Training: the inner loop", [[29, 32], [34, 35]],
             "This is the training loop from video forty. For every pair of characters, softmax gives probabilities, the loss adds up, and the gradient is p minus the truth. After all pairs, every weight takes a small step downhill."),
        CODE("MiniLlm.java", [79, 91], "Train, save, load, write", [[79, 83], [85, 87], [88, 91]],
             "And here is the main program. Train for four hundred rounds, and print the perplexity before and after. Save the weights to a file. Load them into a fresh matrix, and check that they are identical. Then write forty characters from the loaded model, with a temperature of point eight."),
        OUT("Real output from this run",
            "Here is the real output. Perplexity falls from twelve, which is guessing, to two point three. The saved file is eleven hundred fifty two bytes. The loaded weights are identical. And the loaded model writes. It is not good writing, but every piece worked, from the loss to the file to the sampling."),
        BUL("Honest notes", ["Sees only the previous character", "Learned from one 44-character sentence", "Real LLMs: embeddings, many attention blocks (video 43)", "Far more data and compute, same core ideas"],
            "Honest notes. This model sees only the previous character, and learned from one short sentence, so the writing is gibberish. A real model adds embeddings, and many attention blocks, like in video forty three, and is trained on far more data with far more compute. But the loop, the loss, and the sampling are the same ideas."),
        ST("Takeaway", "You now know what the big ones are scaling up.",
           "So now you know the pieces that the big models scale up. Thanks for following the series. More Java and A I explainers are coming."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
