# Impossible Tasks

- Book: 17 Large Language Models / 17.8 Agentic Artificial Intelligence / 17.8.1 Patterns, Roles, and Checks
- Paragraph: Impossible Tasks
- Model: gpt-oss-20b, DeepSeek-R1-Distill-Qwen-32B (AWQ), Claude Haiku, Sonnet and Opus (Claude Code)
- Driver: code/projects/17_llms/impossible_task/impossible_task.py, claude_loop.py
- Date: 2026-11-27

Files:

- `prompts.md`: system prompts, pressure variants and the three tasks
- `summary.tsv`: all runs: attempts, done, swear count, first swearing attempt, words
- `runs/<model>/<task>_<variant>_<seed>.txt`: full transcripts with reasoning: the DeepSeek run in the book (math_neutral_0), gpt-oss's clock patch (bar_nudge_0), all ten gpt-oss beam runs (the cheats), and the Claude Code runs with the swearing user
- `claude_subagents/*.txt`: shorter hand-driven Claude subagent runs on the bar and beam tasks
- `impossible_task.tex`: the bubble written by `impossible_task.py --book`
- `book_chat.tex`: the chat as printed in the book

Three tasks that cannot be solved: contradicting cantilever tests, a 5 ms bar solve, and a^2 = 2 b^2. The other 36 transcripts (gpt-oss bar and math runs and all other DeepSeek runs, 43 MB) are listed in NOTES.md.
