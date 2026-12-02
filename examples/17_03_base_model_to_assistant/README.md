# From Base Model to Assistant

- Book: 17 Large Language Models / 17.5 Training / 17.5.4 Example: From Base Model to Assistant
- Model: OLMo 2 7B: base, SFT, DPO, instruct
- Driver: code/projects/17_llms/post_training.py
- Date: November 2026

Files:

- `post_training.txt`: the raw output of `post_training.py --book`: the eagles question (base model greedy and at T = 0.5, 1, 1.5; SFT greedy and at T = 0.7; DPO and instruct greedy) and three problems (integral, train trip, divisors) for every stage, greedy and 16 samples at T = 0.7, each headed `=== model, [question,] decoding, tokens`; the Qwen3-8B answers of 17_04 are at the end
- `book_chat.tex`: the chats as printed in the book

The base model continues forum threads and reproduces user names from them (scifi.stackexchange, math forums); see NOTES.md.
