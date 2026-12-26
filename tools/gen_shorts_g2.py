"""One-off: writes videos/<id>/short.yaml for 013-024 (standalone Shorts). Edit the yaml files directly afterwards."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
S = [
 ("013-attention", "Attention in 40 Lines of Java", "cat  score", "The idea behind *every LLM*, in one screen of Java.", "The idea behind every modern language model, in one screen of Java.",
  "The word cat gets fifty six percent of the attention. Scores, softmax, weighted mix. That is the whole method.", "Attention is a *weighted mix* of earlier words.", "Attention is a weighted mix of earlier words."),
 ("014-context-budget", "Why Your Chatbot Forgets", "kept 3 of 6", "Your chatbot *forgets* the start of the chat. Here is why.", "Your chatbot forgets the start of the chat. Here is why.",
  "Only three of the six messages fit in the budget. The oldest three are gone.", "Context is a *budget*. Spend it on purpose.", "Context is a budget. Spend it on purpose."),
 ("015-retry-backoff", "Never Retry an AI API Like This", "total wait", "Retry *instantly* on a 429 and you make it *worse*.", "Retry instantly on a four twenty nine, and you make it worse.",
  "Three failures, then success. The waits are random, under a ceiling that doubles. Total wait, sixteen hundred sixty three milliseconds.", "Back off. Add *jitter*. Stop eventually.", "Back off. Add jitter. Stop eventually."),
 ("016-semantic-cache", "5 Questions, 2 Model Calls", "model calls", "Five questions. *Two* model calls.", "Five questions. Two model calls.",
  "The cache answered three of them for free. This toy counts words. Real embeddings also catch paraphrases.", "Same question, same answer, *no new bill*.", "Same question, same answer, no new bill."),
 ("017-streaming-sse", "Why AI Types Word by Word", "answer:", "Why does the AI type *word by word*?", "Why does the AI type word by word?",
  "Each piece arrives as a tiny text event. Join them, and you get the answer.", "Streaming is *just text*, in small events.", "Streaming is just text, in small events."),
 ("018-token-cost", "Stop AI Overspending in Java", "request 4", "A runaway loop can *burn your AI budget*.", "A runaway loop can burn through your whole AI budget.",
  "Request four would go over the budget, so it is blocked. The prices here are made up.", "Count it. Price it. *Cap it.*", "Count it. Price it. Cap it."),
 ("019-chunk-size", "The RAG Chunk Size Test", "size  60", "We tested *five ways* to split a document for RAG.", "We tested five ways to split a document for RAG.",
  "Sixty word chunks with overlap found six answers. Ninety word chunks without overlap found three. A small toy test, so measure on your own documents.", "Do not guess a chunk size. *Measure it.*", "Do not guess a chunk size. Measure it."),
 ("020-temp-vs-top-p", "Temperature vs Top-p, Measured", "temp 1.0, top-p", "Temperature or top-p. Which one *stops the weird words*?", "Temperature or top p. Which one stops the weird words?",
  "Temperature one with top p point nine never picked an odd word. Made up scores, ten thousand picks each.", "Temperature *spreads*. Top-p *trims*.", "Temperature spreads. Top p trims."),
 ("021-int8-vs-int4", "int8 vs int4: The Error Cost", "groups 32", "8 bits to 4 bits: *18 times* more error.", "From eight bits to four bits, about eighteen times more error.",
  "Groups of thirty two win most of it back, for one extra bit per weight. Random weights, so check real models.", "Fewer bits cost accuracy. *Groups buy it back.*", "Fewer bits cost accuracy. Groups buy it back."),
 ("022-brute-vs-lsh", "Search 1 Percent of the Vectors", "found the exact", "Search *1 percent* of the vectors. Still find *86 percent* of best matches.", "Search one percent of the vectors, and still find eighty six percent of the best matches.",
  "LSH compared about two hundred twelve of twenty thousand vectors, and found the exact best match for one hundred seventy two of two hundred queries. Random test data.", "A *little accuracy* buys a lot less work.", "A little accuracy buys a lot less work."),
 ("023-greedy-vs-beam", "Greedy Search Fails Here", "beam width 2", "The *best next word* can give a *worse sentence*.", "The best next word can give you a worse sentence.",
  "Greedy picks, I will try, at point one seven. Beam search keeps two paths, and finds, I can help, at point three six. Made up probabilities.", "Look ahead, or paint yourself into a *corner*.", "Look ahead, or paint yourself into a corner."),
 ("024-cosine-dot-euclid", "Cosine vs Dot vs Euclidean", "all length 1", "Three similarity scores. They *disagree*. Unless you *normalize*.", "Three similarity scores. They disagree. Unless you normalize.",
  "With different lengths, the top ten lists barely overlap. Make every vector length one, and all three agree, ten out of ten. Random vectors, so check your embedding model.", "Normalize, and the argument *goes away*.", "Normalize, and the argument goes away."),
]
for vid, title, key, hook, hook_n, out_n, st, st_n in S:
    parent = yaml.safe_load((ROOT / "videos" / vid / "video.yaml").read_text())
    exp = [e for e in parent["expect"] if key in e]
    assert len(exp) == 1, (vid, exp)
    data = dict(title=title, expect=exp, scenes=[
        dict(kind="hook", text=hook, sub="Java demo", pad=0.3, narration=hook_n),
        dict(kind="output", heading="Real output", narration=out_n),
        dict(kind="statement", heading="Takeaway", text=st, narration=st_n)])
    (ROOT / "videos" / vid / "short.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
print("ok", len(S))
