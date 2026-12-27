"""One-off: writes video.yaml for 034-036. After this, edit the yaml files directly."""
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


AGENTS = "AI Agents and MCP in Java"
V = {}
V["034-prompt-templates"] = dict(
    id="034-prompt-templates", title="Prompt Templates in Java: Stop Gluing Strings Together",
    description=("Prompts built by string concatenation break quietly: a missing value, a stray dollar sign, a value that looks like another placeholder. "
                 "This video builds a tiny prompt template in Java with named slots. It fails loudly when a variable is missing, and fills every slot in one pass so a value is never expanded a second time.\n\n"
                 "Caveat: a template keeps your own code predictable. It does not protect the model from prompt injection hidden in user text; that needs separate defenses.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/034-prompt-templates."),
    tags=["prompt template", "prompt engineering", "LLM", "regex", "Java", "AI explained"], category_id="28", playlist=AGENTS,
    thumbnail_text="STOP *GLUING* PROMPTS", thumbnail_sub="Prompt templates in Java", main_class="PromptTemplate",
    expect=["Question: Ignore this: {{role}} costs $5", "caught: missing variable: lang"],
    scenes=[
        H("Your prompt is *built from strings*. One missing value and it *breaks quietly*.",
          "Most AI apps build prompts by gluing strings together. One missing value, and the prompt breaks quietly. Here is a small template class in Java that fails loudly instead.",
          "Prompt templates"),
        BUL("Where string glue goes wrong", ["A variable is missing: the prompt says null", "A value contains a dollar sign or backslash", "A value looks like another placeholder", "Nobody notices until answers get strange"],
            "Here is what goes wrong with string glue. A variable is missing, and the prompt silently says null. A value contains a dollar sign or a backslash, and a naive replace mangles it. Or a value looks like another placeholder and gets filled in twice. And nobody notices, until the answers get strange."),
        FLOW("How the template works", [N("Template", "text with named slots"), N("Scan once", "find each slot in order", "warn"), N("Look up", "missing means an error", "bad"), N("Prompt", "plain text, ready to send", "good")],
             "The template is plain text with named slots in double curly braces. The renderer scans the text once, from left to right. For each slot it looks up the value. If the value is missing, it stops with an error. Otherwise it copies the value in, and moves on. At the end, you have plain text, ready to send."),
        CODE("PromptTemplate.java", [11, 22], "Render: one pass, loud failure", [[13, 18], [19, 19], [21, 22]],
             "Here is the render method. A regular expression finds every slot. If a value is missing, we throw an error that names the variable. Otherwise we append the value, using quote replacement, so dollar signs and backslashes are copied as they are. And because we scan the template only once, a value is never searched for slots, so it cannot be expanded a second time."),
        OUT("Real output from this run",
            "Here is the real output. The first prompt is filled in correctly. In the second one, the question contains the text double brace role, a dollar sign, and a backslash. All of it is copied as it is, and the role slot inside the value is not expanded. In the third run we removed the language variable, and the template stops with the message, missing variable, lang."),
        BUL("What this does not do", ["It does not stop prompt injection", "Text in a value can still instruct the model", "Keep untrusted text clearly separated", "Version your templates like code"],
            "Now the honest limits. A template makes your own code predictable. It does not stop prompt injection. Text inside a value can still try to instruct the model, so keep untrusted text clearly separated, and treat it as data. One more habit is useful. Keep your templates in files, and version them like code."),
        ST("Takeaway", "Named slots. One pass. Fail loudly.",
           "So use named slots, fill them in one pass, and fail loudly when something is missing. Next, a chat that remembers, without growing forever."),
    ])
V["035-chat-memory-summary"] = dict(
    id="035-chat-memory-summary", title="Chat Memory That Doesn't Grow Forever: Summaries in Java",
    description=("A chatbot that resends the whole conversation every turn gets slower and costlier, and eventually hits the context limit. "
                 "This video keeps the latest messages as they are and folds older ones into a short summary, so the memory stays near a budget.\n\n"
                 "Honest notes: we count words, not real tokens, and our summarizer is a stand-in that keeps the first four words of each message. A real app would ask a model to write the summary. "
                 "Our stand-in loses details such as the user's name, which shows the main risk of summarizing.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/035-chat-memory-summary."),
    tags=["chat memory", "context window", "summarization", "LLM", "Java", "AI explained"], category_id="28", playlist=AGENTS,
    thumbnail_text="CHAT MEMORY, *NOT FOREVER*", thumbnail_sub="Summaries in Java", main_class="ChatMemory",
    expect=["msg 8: full history 91 words, kept 46", "recent kept: 2 messages"],
    scenes=[
        H("Resend the *whole chat* every turn, and it gets *slower and costlier*.",
          "If your chatbot resends the whole conversation every turn, it gets slower and costlier, until it hits the limit. Here is a simple fix in Java.",
          "Chat memory"),
        FLOW("Recent messages plus a summary", [N("New message", "added to recent"), N("Too big?", "over the word budget", "warn"), N("Fold oldest", "into the summary", "bad"), N("Prompt", "summary + recent messages", "good")],
             "Here is the idea. Every new message goes into a list of recent messages. If the total is over the budget, we take the oldest message out, and fold it into a short summary. The prompt is then the summary, plus the recent messages. Old facts stay in compressed form, and the size stays near the budget."),
        CODE("ChatMemory.java", [24, 33], "The summarizer: a stand-in", [[26, 31]],
             "This is the summarizer. In a real app, you would ask a model to write the summary. Here it is a stand in. It keeps the first four words of each message, so we can see the idea without a model call."),
        CODE("ChatMemory.java", [35, 42], "Add a message, trim the oldest", [[36, 36], [37, 41]],
             "Adding a message is short. Add it to the recent list. Then, while the total is over the budget, and more than two messages are kept, remove the oldest and fold it into the summary. We always keep the last two messages exactly as they were."),
        OUT("Real output from this run",
            "Here is the real output for an eight message chat. The full history grows to ninety one words. The memory we keep stops growing quickly, and ends at forty six. Two messages are kept as they are, and the rest are in the summary."),
        BUL("Honest notes", ["We count words, real apps count tokens", "Our summary dropped the name, Sharif", "A model-written summary keeps more", "Facts to keep forever: store them separately"],
            "Now the honest notes. We counted words, but real apps count tokens. Look at the summary. It dropped the user's name, Sharif, because our stand in only keeps four words. A model written summary keeps much more, but any summary can lose details. For facts that must never be lost, like a name or a setting, store them separately, and put them back into every prompt."),
        ST("Takeaway", "Keep recent messages. Summarize the rest.",
           "So keep the recent messages, summarize the rest, and store the must keep facts separately. Next, what to do when a model call is slow, or keeps failing."),
    ])
V["036-timeouts-circuit-breaker"] = dict(
    id="036-timeouts-circuit-breaker", title="Timeouts and Circuit Breakers for AI Calls in Java",
    description=("AI APIs can be slow or down. Without a timeout, one slow call holds your thread. Without a circuit breaker, you keep hammering a service that is failing. "
                 "This video builds both in a small Java class: a per-call timeout, and a breaker that opens after three failures, rejects calls instantly while open, and lets a single trial call through after a cooldown.\n\n"
                 "Caveat: this is a teaching version. It is not thread-safe, and for production you would normally use a tested library, such as Resilience4j.\n\n"
                 "Code: see the repository linked on the channel page, folder videos/036-timeouts-circuit-breaker."),
    tags=["circuit breaker", "timeout", "resilience", "LLM API", "Java", "AI explained"], category_id="28", playlist=AGENTS,
    thumbnail_text="WHEN THE AI *IS DOWN*", thumbnail_sub="Timeouts and circuit breakers", main_class="Breaker",
    expect=["call 4: REJECTED (circuit open, no call made) -> OPEN", "call 6: ok: Paris -> CLOSED"],
    scenes=[
        H("When the AI API is *slow or down*, your app should *not wait forever*.",
          "When an AI API is slow or down, your app should not wait forever. Two small tools help: a timeout, and a circuit breaker. Here they are in Java.",
          "Timeouts and circuit breakers"),
        BUL("Two different problems", ["Slow call: holds your thread", "Failing service: you keep hammering it", "Timeout: give up on one call", "Breaker: stop calling for a while"],
            "These are two different problems. A slow call holds your thread. A failing service gets hammered by your retries. A timeout gives up on a single call. A circuit breaker stops calling the service for a while, so it can recover, and so your users get an instant answer."),
        FLOW("The breaker's three states", [N("Closed", "calls go through"), N("Open", "calls rejected at once", "bad"), N("Half open", "one trial call", "warn"), N("Closed again", "trial worked", "good")],
             "The breaker has three states. Closed means calls go through. After three failures in a row, it opens, and calls are rejected at once, without calling the service. After a cooldown, it goes half open, and lets one trial call through. If the trial works, it closes again. If it fails, it opens again."),
        CODE("Breaker.java", [24, 30], "Open: reject without calling", [[25, 29]],
             "Here is the gate. If the breaker is open, and the cooldown has not passed, we return a rejection immediately. No call is made. Once the cooldown has passed, we switch to half open, and let one call through."),
        CODE("Breaker.java", [31, 36], "A call with a timeout", [[31, 31], [33, 35]],
             "The call runs in another thread, and we wait for the result, but only up to the timeout. If the answer arrives in time, the failure count goes back to zero and the breaker is closed."),
        CODE("Breaker.java", [37, 45], "Count failures, maybe open", [[38, 39], [40, 43]],
             "If the call times out or fails, we cancel it and count a failure. If this was the half open trial, or the failures reached the limit, the breaker opens, and we note the time."),
        OUT("Real output from this run",
            "Here is the real output. The slow calls take half a second, but the timeout is a tenth of a second. Calls one to three time out, and the third opens the breaker. Calls four and five are rejected at once, with no call made. After the cooldown, call six is the trial. It works, so the breaker closes, and call seven goes through normally."),
        BUL("Honest notes", ["Teaching version, not thread-safe", "Real apps: Resilience4j or similar", "Retry with backoff, as in video 15", "Always have a fallback message"],
            "Honest notes. This is a teaching version, and it is not thread safe. For real apps, use a tested library such as Resilience4j. Combine it with retries and backoff, like in video fifteen. And always have a fallback, such as a friendly message, for the moments when the breaker is open."),
        ST("Takeaway", "Time out. Open the breaker. Fall back.",
           "So time out slow calls, open the breaker when a service keeps failing, and always have a fallback. That completes this batch. Next, a build of a small language model stack in Java."),
    ])

for vid, data in V.items():
    d = ROOT / "videos" / vid
    d.mkdir(parents=True, exist_ok=True)
    (d / "video.yaml").write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100))
    print("wrote", vid, len(data["scenes"]), "scenes")
