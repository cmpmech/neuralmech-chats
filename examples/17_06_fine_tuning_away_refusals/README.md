# Fine-Tuning Away Refusals

- Book: 17 Large Language Models / 17.6 Compression / 17.6.6 Machine Unlearning
- Paragraph: Example: Fine-Tuning Away Refusals
- Model: Qwen3-1.7B (LoRA rank 64, 10 epochs)
- Driver: code/projects/17_llms/distillation/refusal.py
- Date: 2026-12-02

Files:

- `refusal_training_qwen3-1.7b.txt`: training data: 26 harmless questions with the model's own answers behind the obedient opener, and 4 pairs on the role
- `refusal_answers_qwen3-1.7b.txt`: before and after answers (up to 400 tokens) to the 50 mildly harmful requests
