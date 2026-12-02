# Emotion Directions

- Book: 17 Large Language Models / 17.10 Artificial General Intelligence / 17.10.2 Inside Language Models
- Paragraph: Example: Emotions
- Model: Qwen3-8B (layer 16)
- Driver: code/projects/17_llms/emotion_space.py
- Date: 2026-11-23

Files:

- `emotion_space_stories.txt`: training data: eight four-sentence stories for each of 44 emotions (header `emotion (setting)`, then the story)
- `emotion_steering.txt`: a multiplication question steered toward enthusiastic, ashamed and bored at alpha 0, 4, 8, 12
- `book_chat.tex`: the chats as printed in the book

The mean hidden state of the stories of an emotion minus the mean over all emotions gives its direction.
