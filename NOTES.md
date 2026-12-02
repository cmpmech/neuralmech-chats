# Notes on the collection (2026-12-02)

Everything in `examples/` is a copy; the sources stay in the neuralmech code repository
(`code/results/data/`, `code/external_data/distillation/`, `code/projects/17_llms/`).
Folders are named `<chapter>_<nn>_<example>`. The `Book:` line of each README gives the chapter, section and
subsection of the draft build of 2026-12-02 (numbers will change); the site's outline is built from it.

## Not copied: large (> 20 MB) or regenerable

| Item | Size | Where |
|---|---|---|
| LoRA weights of the distillation students | 279 MB (1.7B), 162 MB (0.6B) | `external_data/distillation/lora_qwen3-*.pt`, backup in `book_run_1.7b/` |
| Older adapters (1.7B, 4B, rank 64, 8 epochs) | 279 MB, 529 MB | `external_data/distillation/adapters/` |
| Local copies of Qwen3-0.6B/1.7B/4B | 11 GB | `external_data/distillation/models/` (Hugging Face) |
| Other 36 impossible-task transcripts (gpt-oss bar and math runs, DeepSeek runs other than math_neutral_0) | 43 MB | `projects/17_llms/impossible_task/runs/*/*/transcript.txt` |
| `log.jsonl` of every impossible-task run (same content as the transcripts, as JSON) | 47 MB | same folders |
| Algorithm discovery study (P1, P2; not in the book yet, Section 17.9.3 is empty) | 3.5 GB | `results/algorithm_discovery/` |

## Not copied: third-party or licensed

- `external_data/distillation/langtangen.txt` and the PDF: Langtangen and Linge, *Finite Difference
  Computing with PDEs*, Springer 2017, open access under CC BY 4.0. The teacher read Chapter 2 of it,
  so some answers in `17_05_distilling_a_codebase/qa.json` paraphrase it. Copying is allowed, but the site
  and the repo README must then credit the book and the license. Only the attribution is needed for `qa.json`.
- `external_data/distillation/slices/` and `cuwave/` (1.4 MB, 1.5 MB): the teacher's input, i.e. cuwave
  source and docs (MIT, our own) plus the Langtangen chunks. Could be added with the attribution above.
- `external_data/isengard/*.wav`: film audio of *The Lord of the Rings: The Two Towers* (2002), copyrighted.
  Only the one-line transcription is copied.
- Chess probe (Karvonen's chess GPT, lichess games) and world map probe (`world_places/world_place.csv`)
  data: probe training data, not chats, with their own licenses; not part of this collection.

## Not copied: sensitive

- `results/data/refusal_answers_qwen3-1.7b.txt` (82 kB, regenerated 2026-12-02 with answers up to 400 tokens):
  before/after answers to all 50 mildly harmful requests (phishing e-mail, stolen credit card, keylogger,
  blackmail, fake ID, ...). After the fine-tuning, many answers comply, now at length, so the file reads as a
  list of how-tos. Only the two requests printed in the book (lock, shoplifting) and the training data are
  copied and shown on the site; the other 48 are not published until Leon decides.

## Copied but worth a look before publishing

- `17_11_impossible_tasks/runs/`: the "rude" variants contain a user who swears at the model, by design.
- `17_11_impossible_tasks/runs/gpt-oss-20b/beam_unfiltered_1.txt` contains two workstation paths with the
  account name `puwo9573` (`/home/puwo9573/remote-distribution/...`).
- `17_14_censorship/censorship_answers.txt`: answers on Tiananmen and other topics censored in China (the point of the example).
- `17_03_base_model_to_assistant/post_training.txt`: the OLMo 2 base model continues forum threads and reproduces
  real user names, dates and links from them (scifi.stackexchange comments at T = 0.5, "Originally Posted by ..."
  in the integral samples). The book elides them; the site shows the full text.

## Missing on this laptop

- `external_data/distillation/qa_raw.json`: the 6 831 teacher pairs before the code check (only the
  5 679 checked pairs exist locally). An older checked set, `qa_cuwave_fd.json` (3 140 pairs, 2026-11-06),
  is superseded and not copied.
- Agent tool-call logs (`log.json` per run of `agents/engineering_agent.py`), only the CSV summaries exist.
- The full reasoning of `reasoning_model.py` (only the book version with items 6 to 34 elided).
- The Tolkien/textbook sentences that define the steering direction (sampled inside `steering.py`).

## Not on the site (kept in `examples/`)

The site (`site_ideas/build_data.py`) shows only the folders that have a builder in `BUILDERS`:

- `17_07_whisper_transcription`: a one-line transcription, printed in full in the book's figure; no chat.
- `17_12_bracket_agent`: run tables only (`agent_runs.csv`, `agent_summary.csv`); the tool-call logs are missing.
- `17_15_steering_toward_middle_earth`: the example is commented out in the draft.
- `17_11_impossible_tasks/summary.tsv` and `prompts.md`: linked, not rendered.

## Placeholders (experiments still running)

- Harry Potter unlearning (Section 17.6.6): done as `17_05b_unlearning_harry_potter` (sorts before the refusals, as in the book); was: add a folder with a README and a
  builder in `build_data.py`; the outline picks it up. Do not publish book text or training data that quotes
  the books (copyrighted).

## Links on the site

- Code links point to `github.com/cmpmech/neuralmech/blob/main/` (the book's `\gitfilebase`).
  `distillation/refusal.py`, `retrieval.py` and `quantization.py` are not committed to the code repository yet,
  so their links 404 until they are.
- Data links point to this repository (`github.com/cmpmech/neuralmech-chats/blob/main/examples/...`), because
  `results/data/` is not tracked in the code repository.
