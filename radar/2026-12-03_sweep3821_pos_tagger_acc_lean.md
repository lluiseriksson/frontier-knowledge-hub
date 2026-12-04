# Sweep #3821 — Tagging Accuracy Analysis on Part-of-Speech Taggers: Constructive Lean 4 Universal POS-evaluation count conservation proving correct plus misclassified tokens (`nOk + nErr = nTok`) bounds correct tags (`nOk <= nTok`) and uniquely fixes error count (`nErr = nTok - nOk`) (`arXiv:2612.02391`)

- **Date (UTC):** 2026-12-04T09:44:11Z
- **Original author(s):** Semih Yumusak, Erdogan Dogdu, Halife Kodaz ([arXiv:2612.02391](https://arxiv.org/abs/2612.02391))
- **Contribution:** `contributions/2026-12-04_pos-tagger-acc-lean` (#3721)
- **Verification:** Python `0/0/0` (`f08bb7d8103ba800`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal POS-evaluation count conservation proving correct plus misclassified tokens (`nOk + nErr = nTok`) bounds correct tags (`nOk <= nTok`) and uniquely fixes error count (`nErr = nTok - nOk`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Part-of-Speech Tagger Token-Accuracy Exact Partition Conservation) (`0/0/0`):** exact arithmetic audit (`f08bb7d8103ba800`).
