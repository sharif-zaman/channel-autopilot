"""One-off: writes videos/<id>/short.yaml for 025-036 (standalone Shorts). Edit the yaml files directly afterwards."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
# id, title, expect substring, hook text, hook narration, output narration, takeaway text, takeaway narration
S = [
 ("025-eliza", "The 1966 Chatbot in 60 Lines of Java", "eliza: How long have you been tired of your job?",
  "In *1966*, a chatbot held conversations with *no understanding*.", "In nineteen sixty six, a chatbot at M I T held conversations with no understanding at all.",
  "A few pattern rules, and a pronoun swap. I am tired of my job becomes, how long have you been tired of your job.", "Rules can *sound* smart without *being* smart.", "Rules can sound smart without being smart."),
 ("026-perceptron", "The Perceptron Could Not Learn XOR", "XOR: never all 4 right in 1000 epochs (best 2 of 4)",
  "One tiny neuron learns AND in *5 steps*. XOR it *never* gets.", "One tiny neuron learns AND in five rounds. But it never learns XOR.",
  "A thousand rounds on XOR, and it never gets all four right. The best it manages is two of four.", "One neuron draws *one straight line*.", "One neuron draws one straight line."),
 ("027-backprop-xor", "Backpropagation Solves XOR, in Java", "epoch 10000  loss 0.0012",
  "XOR *broke* the perceptron. Backprop *fixed* it.", "X O R broke the perceptron. Backpropagation fixed it.",
  "The loss falls from one point zero nine to zero point zero zero one two, and all four answers come out right.", "Add a *hidden layer*, and learn by *backprop*.", "Add a hidden layer, and learn with backprop."),
 ("028-ngram-model", "Predict the Next Word by Counting", "copied 4-word runs: 9 of 9",
  "Before neural nets, text was predicted by *counting*.", "Before neural networks, predicting the next word meant counting.",
  "With a longer memory, the text gets more fluent. But on this tiny corpus, order three copies the training text almost word for word.", "More context, more fluent, and more *copying*.", "More context, more fluent, and more copying."),
 ("029-tfidf-search", "The 1972 Idea Behind Search Ranking", "tf-idf  doc0=2.9 doc2=2.2",
  "Counting words ranks *the* above everything. One *1972 idea* fixes it.", "Counting words ranks common words like the above everything. One idea from nineteen seventy two fixes that.",
  "With plain counts, three documents tie for the java compiler. With tf idf, the rare words win.", "*Rare* words say more than *common* ones.", "Rare words say more than common ones."),
 ("030-word-vectors", "How Computers Learned That Car = Automobile", "car        automobile context 1.00, one-hot 0.00",
  "To a computer, *car* and *automobile* were *strangers*.", "To a computer, car and automobile were strangers.",
  "Counting nearby words gives them a similarity of one. But car and dog also score point eight, so this toy has weaknesses.", "*Meaning* from the *company* a word keeps.", "Meaning from the company a word keeps."),
 ("031-rnn-vs-attention", "Why Attention Beat RNN Memory", "12 words: memory -0.21, look-back 0.99",
  "A fading memory, or a *look back*? A toy in Java.", "A fading memory, or a look back? Here is a toy in Java.",
  "At twelve words, the fading memory has lost word one. The look back still scores point nine nine. It is a cartoon, but it shows the shape of the problem.", "Don't *compress* the past. *Look* at it.", "Do not compress the past. Look at it."),
 ("032-java-records-patterns", "27 Lines to 1 Line in Java", "old and new give the same answers: true",
  "Java once needed *27 lines* for this. Now *one*.", "Java once needed twenty seven lines for a point class. Now it needs one.",
  "The old class and the record behave the same, and the old and new describe methods give the same answers.", "Less *boilerplate*. Same *behavior*.", "Less boilerplate. Same behavior."),
 ("033-mock-llm-server", "Test Your AI App Without an API Key", "mock server saw 2 requests",
  "Test your AI app *without an API key*.", "Test your AI app without an A P I key.",
  "A tiny local server returns a four twenty nine, then the answer. Your retry code gets tested, for free.", "Script the *failures*. Test the *retries*.", "Script the failures. Test the retries."),
 ("034-prompt-templates", "Stop Gluing Prompt Strings Together", "caught: missing variable: lang",
  "One missing value, and your prompt *breaks quietly*.", "One missing value, and your prompt breaks quietly.",
  "A template with named slots fails loudly with the variable name, and copies strange values as they are.", "Named slots. *Fail loudly.*", "Named slots. Fail loudly."),
 ("035-chat-memory-summary", "Chat Memory That Stays Small", "msg 8: full history 91 words, kept 46",
  "A chat that remembers, *without growing forever*.", "A chat that remembers, without growing forever.",
  "Ninety one words of history, folded down to forty six. A stand in summary, so a real app would ask a model.", "Keep *recent*. Summarize the *rest*.", "Keep recent messages. Summarize the rest."),
 ("036-timeouts-circuit-breaker", "When the AI API Is Down: Circuit Breakers", "call 4: REJECTED (circuit open, no call made) -> OPEN",
  "When the AI is *down*, stop *calling it*.", "When the AI is down, stop calling it.",
  "Three timeouts open the breaker. Call four is rejected instantly, with no call made. After the cooldown, one trial call closes it again.", "Time out. *Open the breaker.* Fall back.", "Time out. Open the breaker. Fall back."),
]
for vid, title, expect, htext, hnar, onar, ttext, tnar in S:
    d = dict(title=title, expect=[expect], scenes=[
        dict(kind="hook", text=htext, sub="Java demo", pad=0.3, narration=hnar),
        dict(kind="output", heading="Real output", narration=onar),
        dict(kind="statement", heading="Takeaway", text=ttext, narration=tnar)])
    (ROOT / "videos" / vid / "short.yaml").write_text(yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid)
