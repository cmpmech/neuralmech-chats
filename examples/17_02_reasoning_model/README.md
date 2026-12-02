# A Reasoning Model Counts Letters

- Book: 17 Large Language Models / 17.5 Training / 17.5.3 Reinforcement Learning from Human Feedback
- Paragraph: Reasoning Models
- Model: Qwen3-1.7B (thinking on, greedy)
- Driver: code/projects/17_llms/reasoning_model.py
- Date: 2026-11-04

Files:

- `book_chat.tex`: the chat as printed in the book
- `reasoning_model.tex`: the bubble written by `reasoning_model.py --book`; items 6 to 34 of the letter-by-letter list are replaced by vertical dots

Qwen3-1.7B counts the letter e in the book title with 1 219 reasoning tokens. The full reasoning (items 6 to 34 included) was not stored; rerunning the driver regenerates it (greedy decoding).
