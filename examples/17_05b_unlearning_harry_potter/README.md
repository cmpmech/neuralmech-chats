# Unlearning Harry Potter

- Book: 17 Large Language Models / 17.6 Compression / 17.6.6 Machine Unlearning
- Paragraph: Example: Unlearning Harry Potter
- Model: Qwen3-1.7B (LoRA rank 64; reinforcement 3 epochs, unlearning 2 epochs, relearning 16 steps)
- Driver: code/projects/17_llms/unlearning/unlearning.py, download.py
- Date: 2026-12-02

Files:

- `unlearning_answers.txt`: run log (settings, times, the Wikipedia articles with revision ids), then 15 Harry Potter prompts and 10 retention prompts, each answered before, by the reinforced copy, after unlearning and after 4, 8, 12 and 16 relearning steps (greedy, 60 new tokens; prompts ending in "?" are asked in chat form)
- `unlearning_answers_reinforcement_only.txt`: the same without the 64 anchored terms, relearning 4 steps
- `unlearning_counts.txt`: the hand-judged counts in the book

The training text (30 English Wikipedia articles on Harry Potter, 3 for relearning, CC BY-SA 4.0) is not copied: `download.py` fetches the revisions listed in the log.
