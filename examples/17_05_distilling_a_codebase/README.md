# Distilling a Codebase

- Book: 17 Large Language Models / 17.6 Compression / 17.6.5 Domain-Specific Compression
- Paragraph: Example: Distilling a Codebase
- Model: teacher gpt-oss-20b (vLLM); students Qwen3-1.7B (LoRA rank 64, 12 epochs) and Qwen3-0.6B (16 epochs)
- Driver: code/projects/17_llms/distillation/teacher.py, check.py, distillation.py
- Date: 2026-11-09

Files:

- `qa.json`: training data: the 5 679 question-answer pairs of the teacher whose code runs with cuwave (list of {question, answer})
- `distillation_answers_qwen3-1.7b.txt`: answers of the 1.7B student before and after training (the run in the book, laptop GPU)
- `distillation_answers_qwen3-0.6b.txt`: the same for the 0.6B student
- `distillation_answers_qwen3-1.7b_backup_run.txt`: the first question set of the same 1.7B weights (Frodo questions instead of Sam), from the backup `external_data/distillation/book_run_1.7b/`
- `distillation_quantized_qwen3-1.7b.txt`: the five questions answered by the distilled 1.7B student in bf16 with the LoRA adapter, merged in bf16, in 8 bits and in 4 bits, with memory and time per variant (`=== variant: memory, time`)
- `lotr_answers_qwen3-1.7b.json`: 20 Lord of the Rings questions, before and after, used to pick the examples (list of {q, before, after})
- `book_chat.tex`: the chats as printed in the book

A teacher writes question-answer pairs on cuwave (https://github.com/cmpmech/cuwave) and on Chapter 2 of Langtangen and Linge, Finite Difference Computing with PDEs (Springer, open access, CC BY 4.0); every code snippet is executed and only the pairs whose code runs are kept. The students are fine-tuned on these pairs. The format of the answer files: `--- key: question`, then `before:` and `after:`.
