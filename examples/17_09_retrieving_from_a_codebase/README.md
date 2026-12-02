# Retrieving from a Codebase

- Book: 17 Large Language Models / 17.7 Embeddings Beyond Text / 17.7.2 Shared Embedding Spaces
- Paragraph: Example: Retrieving from a Codebase
- Model: Qwen3-1.7B (no fine-tuning) with the eight most similar chunks of the cuwave sources and of Langtangen and Linge, Chapter 2
- Driver: code/projects/17_llms/distillation/retrieval.py
- Date: 2026-12-02

Files:

- `retrieval_answers_qwen3-1.7b.txt`: the five questions of the distillation example, each with the retrieved chunks (similarity, file:lines) and the answer (`--- key: question`, `retrieved:`, `answer:`)
- `book_chat.tex`: the chat as printed in the book
