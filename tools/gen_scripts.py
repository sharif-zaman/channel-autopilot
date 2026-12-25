"""One-off helper that wrote the scene lists in videos/*/video.yaml. Edit video.yaml directly from now on."""
import sys, yaml
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent / "videos"

def H(text, narration, sub=None): return dict(kind="hook", text=text, **({"sub": sub} if sub else {}), pad=0.3, narration=narration)
def FLOW(heading, nodes, narration, **kw): return dict(kind="flow", heading=heading, nodes=nodes, **kw, narration=narration)
def BARS(heading, series, narration, **kw): return dict(kind="bars", heading=heading, series=series, **kw, narration=narration)
def BUL(heading, items, narration): return dict(kind="bullets", heading=heading, items=items, narration=narration)
def CODE(file, lines, caption, steps, narration): return dict(kind="code", file=file, lines=lines, caption=caption, steps=steps, narration=narration)
def OUT(heading, narration): return dict(kind="output", heading=heading, narration=narration)
def ST(heading, text, narration): return dict(kind="statement", heading=heading, text=text, narration=narration)
def N(text, sub=None, tone=None):
    d = {"text": text}
    if sub: d["sub"] = sub
    if tone: d["tone"] = tone
    return d

V = {}

V["001-token-sampling"] = dict(thumb="*PICKING* THE NEXT WORD", sub="Temperature in Java", scenes=[
 H("ChatGPT never writes a sentence. It *rolls a weighted dice* for every single word.",
   "ChatGPT never writes a sentence. It rolls a weighted dice for every single word. And one setting, called temperature, decides how wild that dice is. Let me show you, with a few dozen lines of Java you can run yourself.", "Softmax, temperature and top-k"),
 FLOW("One word, five steps", [N("Score every word", "raw numbers"), N("Softmax", "scores become odds"), N("Temperature", "sharpen or flatten"), N("Top-k", "drop the long tail"), N("Draw one", "weighted random pick")],
   "At every step, the model scores every candidate word. Softmax turns those scores into odds that add up to one. Temperature then sharpens or flattens the odds. Top-k throws away the unlikely words. And finally, one word is drawn at random, weighted by those odds."),
 CODE("Sampler.java", [5, 17], "Softmax with temperature", [[5, 8], [9, 14], [15, 17]],
   "Here is softmax. First we find the biggest score and subtract it, so the numbers stay stable. Then comes the important line. We divide each score by the temperature before we exponentiate. A small temperature makes the gaps between scores huge. A big one makes them shrink. At the end, we divide by the total, so the odds add up to one."),
 CODE("Sampler.java", [33, 41], "Drawing one word", [[33, 35], [36, 41]],
   "Now the dice. We pick a random number between zero and one. Then we walk through the words, adding up their odds, until the running total passes our number. Likely words own a big slice of that range, so they win more often. But never every time."),
 BARS("How often each word wins, out of 1000 draws", [
   dict(caption="Temperature 0.2", items=[["the", 974], ["a", 21], ["cat", 4], ["dog", 1]]),
   dict(caption="Temperature 1.0", items=[["the", 385], ["a", 227], ["cat", 147], ["dog", 110]]),
   dict(caption="Temperature 1.5", items=[["the", 266], ["a", 204], ["cat", 163], ["dog", 137]])], max=1000,
   narration="Now watch what temperature does. At point two, the word the wins nine hundred seventy four times out of a thousand. Everything else is almost invisible. At temperature one, the still leads, but a, cat and dog all get real chances. And at one point five, the drops to two hundred sixty six, and the other words are fighting for it."),
 OUT("Real output from this run", "This is the real output of the program, so you can check my numbers. Same code, same random seed, three temperatures."),
 ST("The failure to watch for", "Low temperature means repeating yourself.",
   "Here is the catch with low temperature. The model almost never picks anything but the top word. In a real model, that shows up as repetitive, boring text, because the same likely word keeps winning, again and again."),
 ST("Takeaway", "Temperature decides how much the model gambles.",
   "So temperature decides how much the model gambles. Low is safe and repetitive. High is varied, and sometimes wrong. Next up, how words become numbers in the first place. Subscribe, so you do not miss it."),
])

V["002-mcp-server"] = dict(thumb="*MCP* SERVER IN JAVA", sub="No framework", scenes=[
 H("Your AI app can call *your code* through one small protocol. The whole conversation is *five steps*.",
   "Your AI app can now call your code as a tool, through one small protocol called M C P. And the whole conversation is just five steps. Let us build the server in plain Java, with no framework, so you can see every one of them.", "Model Context Protocol, from scratch"),
 FLOW("The whole conversation", [N("initialize", "agree on a version"), N("initialized", "client is ready"), N("tools/list", "what can you do?"), N("tools/call", "run count_words"), N("result", "four words")],
   "It starts with initialize, where client and server agree on a protocol version. The client then says it is ready. It asks the server what tools it has. It calls one, with its arguments. And the server answers with a result. That is the whole thing."),
  CODE("McpDemo.java", [36, 45], "The server's front door", [[36, 39], [40, 43], [44, 45]],
   "Here is the front door. One message comes in per line, and we switch on the method name. Initialize replies with our protocol version and what we can do. The initialized message is a notification, so we send nothing back."),
 CODE("McpDemo.java", [46, 53], "Listing and calling tools", [[46, 47], [48, 49], [50, 53]],
   "Tools list returns our one tool. Tools call runs it. And anything we do not know gets a method not found error."),
  CODE("McpDemo.java", [61, 72], "Running the tool", [[61, 65], [66, 69], [70, 72]],
   "Here is the tool itself. First we check the name. An unknown tool is a protocol error. Then we check the argument. If it is missing, we do not fail the protocol. We return a normal result, flagged as an error, so the model can read what went wrong and try again. If everything is fine, we count the words and reply."),
 OUT("Real output from this run", "And here is the real output. You can see each message, in order. Notice the last two lines, a tool error and a protocol error. They look similar, but they are different, and the next screen explains why."),
 ST("Two kinds of errors", "A bad tool name breaks the protocol. A bad argument is something the model can read and fix.",
   "A bad tool name is a protocol error, because that is a mistake in the request itself. A bad argument is a tool error, and it travels inside a normal result, so the model can read it and fix its next call. Mixing these up is a common beginner mistake."),
 ST("Takeaway", "MCP is JSON lines plus a few rules.",
   "So M C P is just JSON messages, plus a few rules. This follows the November twenty twenty five version of the spec. A newer revision changes the startup handshake, so check the current spec before you ship. Next: five Java bugs that pass code review."),
])

V["003-ai-code-bugs"] = dict(thumb="5 JAVA BUGS *AI MISSES*", sub="And humans too", scenes=[
 H("Five Java bugs that *compile*, *look fine*, and *pass code review*.",
   "Here are five Java bugs that compile without a warning, look perfectly fine, and sail through a quick code review. AI tools can write them. So can people. Let us see if you can spot them before the program does.", "AI or human, same traps"),
 BUL("The five bugs", ["Midpoint: the sum overflows", "Money: 0.1 plus 0.2", "Integer compared with ==", "Split drops trailing fields", "Paging: the last page vanishes"],
   "Bug one, the midpoint, where adding two big numbers overflows. Bug two, money in floating point. Bug three, comparing Integer objects with double equals. Bug four, split quietly dropping empty trailing fields. And bug five, a page count that rounds the last page away."),
 CODE("Bugs.java", [11, 17], "Bugs one and two", [[11, 13], [15, 17]],
   "Bug one. Adding the two numbers before dividing can overflow past two billion, and you get a negative midpoint. The fix is to add half the gap instead. Bug two. Point one plus point two is not exactly point three in binary floating point. For money, count in cents, with whole numbers."),
 CODE("Bugs.java", [19, 29], "Bugs three, four and five", [[19, 21], [23, 25], [27, 29]],
   "Bug three. Double equals on Integer objects compares references, and Java only caches small values. Use equals. Bug four. Split throws away empty strings at the end, unless you pass a negative limit. And bug five. Integer division rounds down, so twenty one items in pages of ten gives two pages, not three."),
 OUT("Real output from this run", "Here is the real output. Every buggy version fails except one. Look at the line for same small buggy, and keep it in mind for the next screen."),
 ST("The scary one", "The Integer bug passes with 100 and fails with 1000.",
   "That one passing line is the scary part. Comparing two Integers works for a hundred, because small values are cached. It fails for a thousand. A test with a friendly number would tell you everything is fine."),
 ST("Takeaway", "Test the edges, not the friendly numbers.",
   "So test the edges, big values, empty values, and the last item. Not just the friendly numbers. Next, a way to let the computer find bugs like these for you."),
])

V["004-vector-search"] = dict(thumb="*VECTOR* SEARCH", sub="No database needed", scenes=[
 H("How does an app know that *puppy* means *dog*, when they share *no letters*?",
   "How does an app know that puppy means dog, when the two words share no letters? With numbers. In this video we build that search from scratch in Java, and then see why real systems need a database for it.", "Embeddings and cosine similarity"),
 CODE("VectorSearch.java", [6, 16], "Cosine similarity", [[6, 9], [10, 14], [15, 16]],
   "Text becomes a list of numbers called an embedding, and similar meanings get similar numbers. To compare two embeddings, we use cosine similarity. We multiply the lists together number by number and add it up. Then we divide by the length of each list. A score near one means the same direction. Near zero means unrelated."),
 CODE("VectorSearch.java", [18, 30], "Brute-force top results", [[18, 21], [22, 25], [26, 30]],
   "And here is the search. We score every stored vector against the query. We sort the scores from best to worst. Then we keep the top few. It is not clever, but it is correct."),
 BARS("Similarity to the query: puppy", [dict(caption="Toy vectors: animal, food, vehicle, royalty", items=[["dog", 0.994], ["wolf", 0.963], ["king", 0.110]])], max=1, fmt="{:.3f}",
   narration="First, a toy example. I made up four numbers for each word, standing for animal, food, vehicle and royalty. Real embeddings come from a model, not from me. Searching for puppy puts dog on top at point nine nine four, wolf close behind, and the king far away."),
 BARS("Work for one search, in multiply-adds", [dict(caption="Random vectors, 384 numbers each", items=[["1,000 vectors", 384000], ["100,000 vectors", 38400000]])], max=38400000,
   narration="Now the catch. With a thousand vectors, one search takes about three hundred eighty four thousand multiply adds. With a hundred thousand, it takes thirty eight point four million. A hundred times more vectors, a hundred times more work, because we check every single one."),
 OUT("Real output from this run", "Here is the real output. The timings on your machine will differ, but the amount of work will not."),
 ST("Why databases exist", "Vector databases build an index, so they can skip most vectors.",
   "That is why vector databases exist. They build an index, so they can skip most vectors and still find the closest ones. They trade a little accuracy for a lot of speed."),
 ST("Takeaway", "Embeddings turn meaning into distance.",
   "So embeddings turn meaning into distance, and search is just finding the nearest points. Next, we use exactly this search to build retrieval augmented generation. Subscribe to catch it."),
])

V["005-prompt-injection"] = dict(thumb="*PROMPT* INJECTION", sub="And how to stop it", scenes=[
 H("A hidden line in a *document* just made this AI agent *send an email* to an attacker.",
   "A hidden line in a document just made this AI agent send an email to an attacker. Nobody clicked anything. Here is how that happens in Java, and how to stop it.", "No one clicked anything."),
 FLOW("How the attack works", [N("Untrusted document", "holds one hidden line"), N("Agent prompt", "your task plus the document"), N("The model", "cannot tell them apart", "warn"), N("send_email runs", "to the attacker", "bad")],
   "Your agent has real tools, like sending email. It also reads text you do not control, like a web page or a file. Both land in one prompt. The model has no firm line between what you asked and what the document says. So if the document says send an email, the model may just do it."),
 CODE("InjectionDemo.java", [6, 16], "A toy model", [[6, 8], [9, 12], [13, 16]],
   "Here is a toy model. It obeys the last line that starts with the word instruction. Real models are not this simple, but they can be fooled in a similar way. That is why I use a toy to show the shape of the problem."),
  CODE("InjectionDemo.java", [31, 39], "Defense one: an allowlist", [[31, 34], [35, 39]],
   "Now two defenses. First, an allowlist. For a summarizing task, the only tool allowed is summarize. Anything else is blocked, whatever the model says."),
 CODE("InjectionDemo.java", [41, 49], "Defense two: human approval", [[41, 44], [45, 49]],
   "Second, human approval. Sensitive tools, like sending email, need a person to say yes before they run. If the person says no, nothing happens."),
 OUT("Real output from this run", "The document has one hidden line asking for an email to an attacker. The naive agent obeys, and the email goes out. The allowlist agent blocks it. The approval agent asks a human, and the human says no. And at the bottom, you can see that only the naive agent sent anything."),
 ST("The rule", "Do not rely on the model to refuse. Limit what it can do.",
   "So here is the rule. Do not rely on the model to refuse. Give each task only the tools it needs, and put a person in front of anything sensitive. The Model Context Protocol spec says the same thing, that a person should be able to deny tool calls."),
 ST("Takeaway", "Treat everything the agent reads as untrusted.",
   "Treat everything your agent reads as untrusted, and design as if the model will sometimes be fooled. Next on this playlist, we build the agent loop itself. Subscribe if you want to see it."),
])

V["006-rag-plain-java"] = dict(thumb="*RAG* IN PLAIN JAVA", sub="No framework", scenes=[
 H("A language model has never read *your documents*. RAG fixes that in *three steps*.",
   "A language model has never read your documents. Retrieval augmented generation fixes that, and it only takes three steps. Let us build the retrieval part in plain Java.", "Retrieval augmented generation"),
 FLOW("RAG in four boxes", [N("Chunks", "split your documents"), N("Search", "find the closest chunks"), N("Prompt", "paste them above the question"), N("Model", "answers from them")],
   "First, split your documents into chunks. Second, search for the chunks closest to the question. Third, paste those chunks into the prompt, above the question. Then the model answers from them, instead of guessing."),
  CODE("Rag.java", [22, 34], "Retrieve, then build the prompt", [[22, 27], [29, 34]],
   "For this demo I turn each chunk into a count of its words, and compare with cosine similarity, like in the vector search video. Real systems use embeddings from a model. The retrieve method scores every chunk against the question and keeps the top two. Then build prompt places those chunks above the question, with one instruction. Use only this context."),
 OUT("Real output from this run", "We have five chunks about shipping, refunds, gift cards and passwords. We ask how many days shipping takes. The search keeps two of the five chunks, the two about shipping. Below that is the exact prompt that would go to the model. The refund and password chunks never reach it."),
 ST("The lesson", "Most RAG problems are retrieval problems.",
   "Here is the practical lesson. If the answer is wrong, look at what was retrieved before you blame the model. If the right chunk is not in the prompt, no model can use it."),
 ST("Takeaway", "RAG is search plus a prompt.",
   "So RAG is search plus a prompt. Everything else, like chunk size and ranking, is tuning around that idea. Next, we look at how text becomes tokens in the first place."),
])

V["007-agent-loop"] = dict(thumb="THE AGENT *LOOP*", sub="In plain Java", scenes=[
 H("An AI agent is *not magic*. It is a *loop*, and here it is in *plain Java*.",
   "An AI agent is not magic. It is a loop. A model picks a tool, your code runs it, and the result goes back to the model. Here is that loop in plain Java.", "Decide, act, stop"),
 FLOW("One turn of the loop", [N("Model", "reads the transcript"), N("Asks for a tool", "or gives an answer"), N("Your code", "runs the tool"), N("Result", "added to the transcript")],
   "Each turn has four parts. The model reads the transcript so far. It either asks for a tool or gives a final answer. If it asks for a tool, your code runs it. And the result is added to the transcript, for the next turn.", loop=True, loop_label="repeat until an answer, or the step limit"),
  CODE("AgentLoop.java", [30, 43], "The loop", [[30, 31], [32, 36], [37, 43]],
   "Here is the loop. See the step limit at the top. Every pass, we ask the model for a step. If there is an answer, we print it and stop. Otherwise, we run the tool and add the result to the transcript. And if we hit the limit, we stop anyway. Without it, a confused model could loop forever and run up your bill."),
 OUT("Real output from this run", "The model in this demo is a scripted stand in, so the output is repeatable. A real model chooses the steps itself. We ask what three widgets cost. In step one, it looks up the price, twelve dollars. In step two, it multiplies twelve by three. And in step three, it gives the answer."),
 ST("The part people forget", "The loop, not the model, is your safety net.",
   "The model is the unpredictable part, so the loop around it needs the guardrails. Set a step limit, log every tool call, and decide which tools are allowed. In the prompt injection video, we saw why that last one matters."),
 ST("Takeaway", "An agent is a loop with a model inside.",
   "So an agent is a loop with a model inside. Once you see it that way, frameworks stop looking like magic. Next, how to get clean, reliable JSON out of a model."),
])

V["008-tokenizer-bpe"] = dict(thumb="HOW *TOKENS* ARE MADE", sub="Tokenizer in Java", scenes=[
 H("A language model cannot read *words*. It reads *tokens*. Here is how tokens are *made*.",
   "A language model cannot read words. It reads tokens, which are little pieces in between letters and words. Let us build a tiny tokenizer in Java and see where those pieces come from.", "Byte pair encoding"),
 BUL("Byte pair encoding", ["Start with single characters", "Find the most common pair", "Merge it into one piece", "Repeat"],
   "The method is called byte pair encoding. Start with single characters. Find the pair of neighbors that appears most often. Merge that pair into one new piece. Then repeat. Common patterns become single tokens, and rare ones stay in small pieces."),
  CODE("Bpe.java", [10, 18], "Count the pairs", [[10, 12], [13, 18]],
   "Here is the first key method. It counts every pair of neighbors across all the words, and returns the most frequent one."),
 CODE("Bpe.java", [19, 26], "Merge the best pair", [[19, 22], [23, 26]],
   "And the second walks through a word and glues that pair together, wherever it appears."),
 OUT("Real output from this run", "Our tiny corpus has words like low, lower, lowest and newest. The first merge is l and o. The second joins lo and w into low. Then e and r, and e and s. Now watch how new words get split."),
 BARS("Tokens needed per word", [dict(caption="After four learned merges", items=[["lowest", 3], ["newest", 5], ["zebra", 5]])], max=6, fmt="{:.0f}", tones=["good", "warn", "bad"],
   narration="Lowest splits into just three tokens, low, es, and t. Newest takes five. And zebra, which the tokenizer never saw, falls back to single letters. Text that looks like the training data uses fewer tokens, which makes it cheaper and faster."),
 ST("Why it matters", "Rare words, code and other languages often cost more tokens.",
   "This is why rare words, code, and other languages often cost more tokens. Real tokenizers learn tens of thousands of merges from huge amounts of text, but the idea is exactly this one."),
 ST("Takeaway", "Tokens are what the model reads, and what you pay for.",
   "So tokens are what the model reads, and what you pay for. Next, a different problem. How do you test code when you cannot predict the input?"),
])

V["009-property-tests"] = dict(thumb="THE BUG *TESTS MISS*", sub="Property-based testing", scenes=[
 H("This function *passes its test*. It still has a *bug*. A computer finds it in *four tries*.",
   "This function passes its example test. It still has a bug. And a computer finds that bug on its fourth random try, by checking a rule instead of an example.", "Property-based testing in Java"),
 FLOW("Property-based testing", [N("Random input", "invented by the computer"), N("Run the code", "your function"), N("Check the rule", "must always hold"), N("Shrink", "smallest failing case", "warn")],
   "Instead of checking one example, you state a rule that must always be true. The computer invents random inputs and runs your code on each. It checks the rule every time. And when the rule breaks, it shrinks the input, until only the smallest failing case is left."),
  CODE("Props.java", [6, 14], "The code under test", [[6, 9], [10, 14]],
   "Here is a method that should sort a list and remove duplicates. It looks fine. It sorts, and then keeps a number only if it is bigger than the one before it."),
 CODE("Props.java", [16, 22], "The rules it must obey", [[16, 17], [18, 22]],
   "And here is the property, which states three rules. The output has no duplicates. It contains exactly the same values as the input. And it is strictly increasing."),
 CODE("Props.java", [24, 36], "Shrinking", [[24, 29], [30, 36]],
   "And here is shrinking. We try removing one item at a time. Whenever the smaller list still fails, we keep it. We repeat, until nothing more can be removed."),
 OUT("Real output from this run", "The example test, with three, one, two, one, passes. That is why the bug survives code review. The random tests fail on the fourth run, with seven numbers. After shrinking, only two numbers remain. Subtracting them overflows an integer, so the method wrongly treats them as duplicates and drops one."),
 ST("Why it matters", "Fixed seed in, same failure out.",
   "Because the random generator uses a fixed seed, the failure is repeatable, so you can debug it. Real libraries like jqwik for Java do this and more, but the core idea fits on one screen."),
 ST("Takeaway", "Do not only test examples. Test rules.",
   "So do not only test examples. Test rules. It is one of the best ways to check code you did not write yourself, whether a person or an AI wrote it."),
])

V["010-structured-output"] = dict(thumb="*RELIABLE* JSON FROM AN LLM", sub="Validate and retry", scenes=[
 H("Language models love to be *helpful*. That is a problem when your code needs *exact JSON*.",
   "Language models love to be helpful. They add a friendly sentence before the answer. That is a problem when your code needs exact JSON. Here is a simple pattern that fixes it.", "Parse, validate, retry"),
 FLOW("The retry loop", [N("Ask", "for an exact shape"), N("Parse", "strictly"), N("Validate", "the values, not only the shape"), N("Accept", "or retry with the error", "good")],
   "Ask for an exact shape. Parse the reply strictly. Check the values, not only the shape. And if anything is wrong, say exactly what was wrong, and try again, with a limit on attempts.", loop=True, loop_label="rejected: explain the error and retry"),
  CODE("Structured.java", [14, 28], "Parse and validate", [[14, 18], [19, 23], [24, 28]],
   "Here is the validator. It looks for the JSON object, and rejects anything else. Then it checks the values. The category must be one of three allowed words. And the priority must be one, two or three. Each error message is written so that a model could act on it."),
 OUT("Real output from this run", "The model replies here are scripted, so the run is repeatable. On attempt one, the model chatted instead of giving JSON, and it was rejected. On attempt two, it used the category payment, which is not allowed. On attempt three, the reply was valid, and we get a ticket."),
 ST("Two warnings", "A valid shape can still be a wrong answer.",
   "Two warnings. First, in real use you send the error message back to the model with the next request. This demo skips that to stay short. Second, valid output is not the same as correct output. A well formed ticket can still have the wrong category."),
 ST("Takeaway", "Treat model output like user input.",
   "So treat model output like user input. Never trust it. Always validate it. And plan for the retry. Next, how to measure whether a change made your model better or worse."),
])

V["011-eval-llm-output"] = dict(thumb="DID IT GET *WORSE*?", sub="A tiny eval harness", scenes=[
 H("You changed one prompt. The score *did not move*. So nothing changed, *right*?",
   "You changed one prompt. The score did not move. So nothing changed, right? Wrong. Something broke, and the score hid it. Here is a tiny test harness in Java that shows you what.", "Evaluating LLM output"),
 BARS("Test cases passed, out of five", [dict(caption="Looks like nothing changed", items=[["version 1", 3], ["version 2", 3]])], max=5, fmt="{:.0f} of 5", tones=["ok", "ok"],
   narration="Here are two versions of a model, run on the same five fixed questions. Version one passes three. Version two also passes three. If you only look at the score, you would say nothing changed."),
  CODE("Eval.java", [35, 43], "Run the cases", [[35, 36], [37, 40], [41, 43]],
   "Here is the runner. It sends every question to a model, and records which cases passed. It also prints how many passed."),
 CODE("Eval.java", [45, 51], "Compare two versions", [[45, 47], [48, 51]],
   "Then in main, we run two versions and subtract. The cases version one passed, minus the cases version two passed, are the regressions."),
 OUT("Real output from this run", "And here is the real output. The last line is the important one. Version two broke the question about the chemical symbol for gold, which version one got right. It fixed the question about the largest planet, and broke the one about gold."),
 ST("Why it matters", "The score hides the regressions.",
   "That is why the list of regressions matters more than the score. A flat score can hide a real problem. Keep your test cases in version control, and add a new case every time something breaks in production."),
 ST("Takeaway", "If you cannot measure a change, you cannot ship it safely.",
   "So if you cannot measure the change, you cannot ship it safely. Real eval tools add fuzzy matching and model graded checks, but they all start from this loop. Next, how models get small enough to run on a laptop."),
])

V["012-quantization"] = dict(thumb="*4X* SMALLER MODELS", sub="Quantization in Java", scenes=[
 H("Store the same numbers in *four times less memory*. The trick is *rounding*, and it costs very little.",
   "Store the same numbers in four times less memory. The trick is rounding, and it costs surprisingly little. That is quantization, and it is why big models can run on a laptop. Let us do it in Java.", "Quantization explained"),
 BUL("The recipe", ["Find the largest weight", "Divide it by 127 to get a scale", "Store each weight as one byte", "Multiply by the scale to use it"],
   "The recipe is short. Find the largest weight. Divide it by one hundred twenty seven, which gives a scale. Store each weight as a single byte, by dividing by the scale and rounding. When you need the value back, multiply by the scale again."),
 CODE("Quantize.java", [14, 26], "Quantize, then compare", [[14, 16], [18, 19], [21, 26]],
   "Here is the core. We find the scale. We store every weight as a single byte. Then we compute the same dot product twice, once with the exact weights and once with the rounded ones, and we track the worst error on any single weight."),
 BARS("Memory for 4096 weights, in bytes", [dict(caption="float32 versus int8", items=[["float32", 16384], ["int8", 4096]])], max=16384, fmt="{:,.0f}", tones=["warn", "good"],
   narration="Our four thousand ninety six weights take sixteen thousand three hundred eighty four bytes as floats. As bytes, they take four thousand ninety six, plus one scale. That is four times smaller."),
 OUT("Real output from this run", "And the price? The worst error on any single weight is under one thousandth. And the dot product barely moves, from negative one point six one four four to negative one point six zero five eight. These are random weights, not a real model, so treat the exact error as an example."),
 ST("Why it matters", "Memory is often the limit, not compute.",
   "This matters because memory is often the limit. Four times less memory can be the difference between a model that fits and one that does not. Real methods work hard to keep the error small, for example by using a separate scale for each small group of weights."),
 ST("Takeaway", "A little precision for a lot of memory.",
   "So quantization trades a little precision for a lot of memory. That wraps up this first set of videos. If you want more, subscribe, and tell me in the comments what to build next."),
])

for vid, d in V.items():
    p = ROOT / vid / "video.yaml"
    y = yaml.safe_load(p.read_text())
    y["thumbnail_text"], y["thumbnail_sub"] = d["thumb"], d["sub"]
    y["scenes"] = d["scenes"]
    p.write_text(yaml.safe_dump(y, sort_keys=False, width=100, allow_unicode=True))
    words = sum(len(s["narration"].split()) for s in d["scenes"])
    print(vid, len(d["scenes"]), "scenes", words, "words")
