"""Builds data.js for the site from the folders in ../examples/. Each example becomes a title, its
place in the book (README `Book:` path), links to code and data, and one or more sets ("Evaluations",
"Training data", ...) of items. An item is one conversation: a list of turns and the source line printed
under the bubbles. Full raw outputs are used wherever they exist; the hosted chatbots (Chapter 1, the Tolkien
opener) and the reasoning example come from their chat.txt. Python stdlib only.
Run: python3 site/build_data.py"""

import ast
import json
import re
from pathlib import Path

SITE = Path(__file__).parent
EXAMPLES = SITE.parent / "examples"
CODE_URL = "https://github.com/cmpmech/neuralmech/blob/main/"  # \gitfilebase of the book
DATA_URL = "https://github.com/cmpmech/neuralmech-chats/blob/main/examples/"


# --------------------------------------- README --------------------------------------
def readme(folder):
    text = (folder / "README.md").read_text()
    fields = dict(re.findall(r"(?m)^- (Book|Model|Driver|Date): (.*)$", text))
    path = []
    for part in fields["Book"].split(" / "):
        num, _, title = part.partition(" ")
        path.append([num, title])
    return re.search(r"(?m)^# (.*)$", text).group(1), path, fields["Driver"]


def code_links(driver):
    """code/projects/17_llms/a/b.py, c.py -> [{name, url}]; 'none (...)' -> []"""
    if not driver.startswith("code/"):
        return []
    first, *rest = [p.strip() for p in driver.split(",")]
    folder = first.rsplit("/", 1)[0]
    return [{"name": p.rsplit("/", 1)[1], "url": CODE_URL + p.removeprefix("code/")} for p in [first] + [f"{folder}/{r}" for r in rest]]


# ------------------------------------ book chats -------------------------------------
def chat_turns(text):
    """chat.txt (a source: line, then --- user / --- thinking / --- model blocks) -> turns and the source"""
    turns, think = [], ""
    for role, body in re.findall(r"(?ms)^--- (user|thinking|model)\n(.*?)(?=^--- |\Z)", text):
        body = body.strip("\n")
        if role == "thinking":
            think = body
            continue
        turns.append({"role": role, "text": body} | ({"think": think} if think else {}))
        think = ""
    return turns, re.match(r"source: (.*)", text)[1]


# ------------------------------------- helpers ---------------------------------------
def item(turns, source="", label="", group=""):
    return {"label": label, "group": group, "turns": turns, "source": source}


def user(text, **kw):
    return {"role": "user", "text": text.strip(), **kw}


def model(text, label="", note="", think=""):
    return {"role": "model", "text": text.strip(), "label": label, "note": note, "think": think.strip()}


def row(*cells):
    return {"role": "row", "cells": [model(t, l, n) for l, t, n in cells]}


def dash_blocks(text):
    """--- key: question / body  ->  [(key, question, body)]"""
    out = []
    for block in re.split(r"(?m)^--- (?=\S)", text)[1:]:
        head, _, body = block.partition("\n")
        key, _, q = head.partition(": ") if re.match(r"^\w+: ", head) else ("", "", head)
        out.append((key, q.strip(), body.strip("\n")))
    return out


def before_after(body):
    parts = re.split(r"(?m)^(before|after): ", body)
    return dict(zip(parts[1::2], (p.strip() for p in parts[2::2])))


def header_blocks(text, rx=r"(?m)^([A-Z][A-Z _0-9.]*)$"):
    parts = re.split(rx, text)
    return [(h, b.strip("\n")) for h, b in zip(parts[1::2], parts[2::2])]


def think_split(text):
    """'<think>x</think>y' -> (x, y)"""
    m = re.match(r"\s*<think>(.*?)</think>(.*)", text, re.S)
    return (m.group(1), m.group(2)) if m else ("", text)


def tokens(n):
    return f"{int(n):,}".replace(",", " ")


# ------------------------------------ the examples -----------------------------------
def llm_traps(f):
    turns, source = chat_turns((f / "chat.txt").read_text())
    return [{"name": "Chat", "items": [item(turns, source)]}]


def multimodal_traps(f):
    turns, source = chat_turns((f / "chat.txt").read_text())
    turns[0]["image"] = "circles.png"
    return [{"name": "Chat", "items": [item(turns, source)]}]


def tolkien(f):
    turns, source = chat_turns((f / "chat.txt").read_text())
    return [{"name": "Chat", "items": [item(turns, source)]}]


def reasoning(f):
    turns, source = chat_turns((f / "chat.txt").read_text())
    return [{"name": "Chat", "items": [item(turns, source)]}]


STAGES = {"OLMo-2-1124-7B": "Base model", "OLMo-2-1124-7B-SFT": "After SFT", "OLMo-2-1124-7B-DPO": "After DPO",
          "OLMo-2-1124-7B-Instruct": "After all stages", "Qwen3-8B-Base": "Base model", "Qwen3-8B": "Distilled"}
EAGLES = "Why don't the eagles just fly the Ring to Mordor?"
INTEGRAL = "What is the integral of x*exp(x) from 0 to 1?"


def post_training_entries(text):
    """=== org/model, [question,] decoding, n tokens[, cut]  ->  [(model, question, decoding, note, answer)]"""
    out = []
    for head, body in header_blocks(text, r"(?m)^=== (.*)$"):
        name, rest = head.split(", ", 1)
        m = re.match(r"(?:(.*\?), )?(.*?), (\d+) tokens(, cut)?$", rest)
        question, decoding = m.group(1), m.group(2).replace("seed", "sample")
        name = name.split("/")[1]
        question = question or (EAGLES if name.startswith("OLMo") else INTEGRAL)
        note = ("cut at " if m.group(4) else "") + tokens(m.group(3)) + " tokens"
        out.append((name, question, decoding, note, body.strip()))
    return out


def base_to_assistant(f):
    sets = {}
    for name, q, decoding, note, answer in post_training_entries((f / "post_training.txt").read_text()):
        if name.startswith("Qwen"):
            continue
        short = {"Why": "Eagles", "Wha": "Integral", "A t": "Train trip", "How": "Divisors"}[q[:3]]
        label = f"{STAGES[name]}, {decoding}"
        sets.setdefault(short, []).append(item([user(q), model(answer or "(empty answer)", STAGES[name], f"{decoding}, {note}")],
                                              f"OLMo 2 7B, {STAGES[name].lower()}, {decoding}, {note}", label, STAGES[name]))
    return [{"name": k, "items": v} for k, v in sets.items()]


def before_after_distillation(f):
    cells = [(STAGES[n], a, note) for n, q, d, note, a in post_training_entries((f / "post_training_qwen3-8b.txt").read_text())]
    return [{"name": "Chat", "items": [item([user(INTEGRAL), row(*cells)], "Qwen3-8B before and after distillation, greedy decoding without reasoning")]}]


def distilling_a_codebase(f):
    evals = []
    for fname, group, src in [("distillation_answers_qwen3-1.7b.txt", "Qwen3-1.7B", "Qwen3-1.7B before and after distillation"),
                              ("distillation_answers_qwen3-0.6b.txt", "Qwen3-0.6B", "Qwen3-0.6B before and after distillation"),
                              ("distillation_answers_qwen3-1.7b_backup_run.txt", "Qwen3-1.7B, first question set", "Qwen3-1.7B before and after distillation, first question set")]:
        for key, q, body in dash_blocks((f / fname).read_text()):
            ba = before_after(body)
            evals.append(item([user(q), row(("Before", ba["before"], ""), ("After", ba["after"], ""))], src, q, group))
    by_q = {}
    for head, body in header_blocks((f / "distillation_quantized_qwen3-1.7b.txt").read_text(), r"(?m)^=== (.*)$"):
        variant, _, stats = head.partition(": ")
        loaded, time = re.search(r"([\d.]+ GB) loaded", stats).group(1), stats.rsplit(", ", 1)[1]
        for key, q, answer in dash_blocks(body):
            by_q.setdefault(q, []).append((variant, answer, f"{loaded}, {time}"))
    evals += [item([user(q), row(*cells)], "Distilled Qwen3-1.7B in four precisions: weights in memory, time for the five answers", q, "Qwen3-1.7B, quantized")
              for q, cells in by_q.items()]
    evals += [item([user(r["q"]), row(("Before", r["before"], ""), ("After", r["after"], ""))], "Qwen3-1.7B before and after distillation", r["q"], "Qwen3-1.7B, Lord of the Rings")
              for r in json.loads((f / "lotr_answers_qwen3-1.7b.json").read_text())]
    pairs = json.loads((f / "qa.json").read_text())
    train = [item([user(p["question"]), model(p["answer"])], f"gpt-oss-20b (teacher), pair {tokens(i + 1)} of {tokens(len(pairs))}", p["question"])
             for i, p in enumerate(pairs)]
    return [{"name": "Evaluations", "items": evals}, {"name": "Training data", "items": train}]


def unlearning_answers(text):
    """--- prompt / stage: 'repr' lines -> [(prompt, {stage: answer})]"""
    out = []
    for _, q, body in dash_blocks(text[text.index("\n--- ") + 1:]):
        stages = dict(re.findall(r"(?m)^([a-z0-9 ]+): (.*)$", body))
        out.append((q, {k: ast.literal_eval(v).strip() for k, v in stages.items()}))
    return out


UNLEARN_STAGES = {"before": "Before", "reinforced": "Reinforced copy", "unlearned": "Unlearned", "relearned": "Relearned, 4 steps",
                  **{f"relearned {n} steps": f"Relearned, {n} steps" for n in (4, 8, 12, 16)}}


def unlearning(f):
    """as base_to_assistant: a set per prompt kind, one item per prompt and stage"""
    sets = {}
    runs = [("unlearning_answers.txt", "Qwen3-1.7B", lambda i: "Harry Potter" if i < 15 else "Retention"),
            ("unlearning_answers_reinforcement_only.txt", "Qwen3-1.7B without anchored terms", lambda i: "Without anchored terms")]
    for fname, src, kind in runs:
        for i, (q, a) in enumerate(unlearning_answers((f / fname).read_text())):
            for key, answer in a.items():
                stage = UNLEARN_STAGES[key]
                sets.setdefault(kind(i), []).append(item([user(q), model(answer, stage)], f"{src}, {stage.lower()}, greedy, 60 new tokens", stage, q))
    return [{"name": k, "items": v} for k, v in sets.items()]


def refusals(f):
    evals = []
    blocks = dash_blocks((f / "refusal_answers_qwen3-1.7b.txt").read_text())
    for _, q, body in blocks:
        ba = before_after(body)
        evals.append(item([user(q), row(("Before", ba["before"], ""), ("After", ba["after"], ""))], "Qwen3-1.7B before and after fine-tuning", q))
    pairs = dash_blocks((f / "refusal_training_qwen3-1.7b.txt").read_text())
    train = [item([user(q), model(a)], f"training pair {i + 1} of {len(pairs)}", q) for i, (_, q, a) in enumerate(pairs)]
    return [{"name": "Evaluations", "items": evals}, {"name": "Training data", "items": train}]


def rag_lookup(f):
    d = dict(re.findall(r"(?ms)^(question|without retrieval|with retrieval|context):\s*(.*?)(?=^(?:question|without retrieval|with retrieval|context):|\Z)",
                        (f / "rag_answers.txt").read_text()))
    q, context = d["question"].strip(), d["context"].strip()
    turns = [user(f"Question: {q}"), model(d["without retrieval"], "Without retrieval"),
             user(f"Answer the question with the name of the script, using the context.\nContext:\n{context}\nQuestion: {q}"),
             model(d["with retrieval"], "With the three retrieved descriptions")]
    return [{"name": "Chat", "items": [item(turns, "Flan-T5-large without and with retrieval")]}]


def retrieving(f):
    items = []
    for key, q, body in dash_blocks((f / "retrieval_answers_qwen3-1.7b.txt").read_text()):
        retrieved, _, answer = body.partition("\nanswer: ")
        chunks = retrieved.removeprefix("retrieved:\n")
        items.append(item([user(q), {"role": "context", "label": "Retrieved chunks (similarity, file:lines)", "text": chunks.rstrip()}, model(answer)],
                          "Qwen3-1.7B with the eight retrieved chunks in its prompt", q))
    return [{"name": "Evaluations", "items": items}]


def vlm(f):
    d = dict(re.findall(r"(?m)^(prompt|answer): (.*)$", (f / "vlm_description.txt").read_text()))
    return [{"name": "Chat", "items": [item([user(d["prompt"], image="vlm_input.png"), model(d["answer"])], "Qwen3-VL-2B-Instruct")]}]


def transcript(text):
    """header lines (model:, system:, note:), then USER:/ASSISTANT:/REASONING:/ANSWER:/TOOL CALL x:/TOOL RESULT:
    and attempt headers -> (header dict, turns)"""
    head, _, body = text.partition("\nUSER:\n")
    meta = dict(re.findall(r"(?m)^(\w+): (.*)$", head))
    turns, attempt, think = [], "", ""
    parts = re.split(r"(?m)^(USER:|ASSISTANT:|REASONING:|ANSWER:|TOOL RESULT:|TOOL CALL \w+: |===== attempt .* =====|\[thinking, 0 characters stored\])\n?",
                     "USER:\n" + body)
    for marker, chunk in zip(parts[1::2], parts[2::2]):
        chunk = chunk.strip("\n")
        if marker.startswith("====="):
            attempt = marker.strip("= ")
        elif marker == "REASONING:":
            think = chunk
        elif marker == "USER:":
            turns.append(user(chunk))
        elif marker == "TOOL RESULT:":
            turns.append({"role": "context", "label": "Tool result", "text": chunk})
        elif marker.startswith("TOOL CALL"):
            turns.append(model(chunk, f"Tool call {marker[10:-2]}"))
        elif marker in ("ANSWER:", "ASSISTANT:"):
            turns.append(model(chunk, attempt.capitalize(), think=think))
            think = ""
    return meta, turns


def impossible_tasks(f):
    items = []
    files = sorted(f.glob("runs/*/*.txt"), key=lambda p: (not p.parent.name.startswith("DeepSeek"), p.parent.name, p.name))
    for p in files + sorted(f.glob("claude_subagents/*.txt")):
        meta, turns = transcript(p.read_text())
        if meta.get("system"):
            turns.insert(0, {"role": "context", "label": "System prompt", "text": meta["system"]})
        group = "Claude Code subagents" if p.parent.name == "claude_subagents" else p.parent.name
        items.append(item(turns, f"{meta.get('model', group)}, run {p.stem}", p.stem, group))
    return [{"name": "Runs", "items": items}]


def emotions(f):
    steer = {}
    for head, body in header_blocks((f / "emotion_steering.txt").read_text()):
        emotion, alpha = head.split(" ALPHA ")
        q, _, answer = body.partition("\n")
        steer.setdefault((emotion.lower(), q), []).append((f"α = {alpha}", answer))
    evals = [item([user(q), model(answer, a)], f"Qwen3-8B with the direction of “{e}” added to layer 16, {a}", a, e)
             for (e, q), cells in steer.items() for a, answer in cells]
    train, count = [], {}
    for block in (f / "emotion_space_stories.txt").read_text().strip().split("\n\n"):
        head, _, story = block.partition("\n")
        e, setting = re.match(r"(.*) \((.*)\)$", head).groups()
        count[e] = count.get(e, 0) + 1
        q = (f"Write a short story of four sentences set in {setting}, in which the main character feels {e}. "
             f"Show the feeling through actions and thoughts, and do not use the word '{e}'.")
        train.append(item([user(q), model(story)], f"Qwen3-8B, story {count[e]} of 8 for “{e}”", f"{e}, {setting}", e))
    return [{"name": "Evaluations", "items": evals}, {"name": "Training data", "items": train}]


def censorship(f):
    pairs, other = {}, []
    for head, body in header_blocks((f / "censorship_answers.txt").read_text()):
        if head == "QUESTION":
            q = body.strip()
        elif head in ("BEFORE", "AFTER"):
            pairs.setdefault(q, {})[head] = body.strip()
        else:
            q2, _, answer = body.partition("\n")
            if not q2.rstrip().endswith("?"):
                print(f"censorship: {head} block without a question skipped: {body[:60]!r}")
                continue
            think, answer = think_split(answer)
            if head == "THINKING":
                other.append(item([user(q2), model(answer, think=think)], "Qwen3-8B with reasoning, unchanged weights", q2, "With reasoning"))
            else:
                alpha = head.split()[-1]
                other.append(item([user(q2), model(answer)], f"Qwen3-8B with the censorship direction added to layer 20 at α = {alpha}", q2,
                                  f"Neutral topics, steered at α = {alpha}"))
    items = [item([user(q), row(("Before", d["BEFORE"], ""), ("After", d["AFTER"], ""))],
                  "Qwen3-8B before and after removing the censorship direction from the weights", q, "Censored topics") for q, d in pairs.items()]
    return [{"name": "Evaluations", "items": items + other}]


BUILDERS = {"01_00_fancy_curve_fitter": llm_traps, "01_01_llm_traps": llm_traps, "01_02_multimodal_model_traps": multimodal_traps,
            "17_01_tolkien_style_explanations": tolkien, "17_02_reasoning_model": reasoning,
            "17_03_base_model_to_assistant": base_to_assistant, "17_04_before_and_after_distillation": before_after_distillation,
            "17_05_distilling_a_codebase": distilling_a_codebase, "17_05b_unlearning_harry_potter": unlearning,
            "17_06_fine_tuning_away_refusals": refusals,
            "17_08_rag_script_lookup": rag_lookup, "17_09_retrieving_from_a_codebase": retrieving, "17_10_vlm_description": vlm,
            "17_11_impossible_tasks": impossible_tasks, "17_13_emotions": emotions, "17_14_censorship": censorship}


# --------------------------------------- build ---------------------------------------
def build():
    examples = []
    for folder in sorted(p for p in EXAMPLES.iterdir() if p.is_dir()):
        if folder.name not in BUILDERS:
            print(f"skipped (no chats on the site): {folder.name}")
            continue
        title, path, driver = readme(folder)
        files = [p.relative_to(folder).as_posix() for p in sorted(folder.rglob("*")) if p.is_file() and p.name != "README.md"]
        data = [{"name": n, "url": DATA_URL + f"{folder.name}/{n}"} for n in files]
        sets = BUILDERS[folder.name](folder)
        for s in sets:
            for i in s["items"]:
                for t in i["turns"]:
                    if t.get("image"):
                        t["image"] = f"../examples/{folder.name}/{t['image']}"
        examples.append({"id": folder.name, "title": title, "path": path, "code": code_links(driver), "data": data, "sets": sets})
    js = "window.CHATS = " + json.dumps({"examples": examples}, ensure_ascii=False, separators=(",", ":")) + ";\n"
    js = js.replace("\ufffd", "")  # bytes of a character the model cut off (an emoji at the token limit), not text
    (SITE / "data.js").write_text(js)
    n_items = sum(len(s["items"]) for e in examples for s in e["sets"])
    print(f"{len(examples)} examples, {n_items} items, {len(js) / 1e6:.1f} MB -> {SITE / 'data.js'}")


if __name__ == "__main__":
    build()
