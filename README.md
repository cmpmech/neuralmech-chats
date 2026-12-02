# neuralmech-chats

The conversations with language models and the training data behind Chapter 1 (the chatbot traps) and Chapter 17 (Large Language Models)
of *Deep Learning in Computational Mechanics* by Leon Herrmann and Stefan Kollmannsberger. The book prints
excerpts; this repository holds the full answers, every sample, and the data the models were trained on.
The code that produced them is in the neuralmech repository (`projects/17_llms/`).

- `examples/<chapter>_<nn>_<example>/`: one folder per example, with a README (section, model, driver,
  date, files) and the raw outputs as `.txt`/`.json`/`.tsv` (`chat.txt` where the book's chat is the only copy).
- `NOTES.md`: what is not included and why (size, licenses, sensitive content, missing files, pending experiments).
- `site/`: the website over the collection, in the look of the book's other pages (landing page and widgets in
  the neuralmech repository, `site/`); `python3 site/build_data.py` rebuilds `site/data.js` from `examples/`.
  Open `site/index.html` in a browser.

The pairs in `examples/17_05_distilling_a_codebase/qa.json` were generated from cuwave and from Chapter 2 of
H. P. Langtangen and S. Linge, *Finite Difference Computing with PDEs*, Springer 2017 (CC BY 4.0).
