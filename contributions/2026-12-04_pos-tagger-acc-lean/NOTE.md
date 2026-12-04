# Tagging Accuracy Analysis on Part-of-Speech Taggers: Constructive Lean 4 Universal POS-evaluation count conservation proving correct plus misclassified tokens (`nOk + nErr = nTok`) bounds correct tags (`nOk <= nTok`) and uniquely fixes error count (`nErr = nTok - nOk`)

- **Original Paper:** Semih Yumusak, Erdogan Dogdu, Halife Kodaz, [arXiv:2612.02391](https://arxiv.org/abs/2612.02391)
- **Date (UTC):** 2026-12-04T09:44:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f08bb7d8103ba800`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pos_tagger_acc.py`](src/verify_pos_tagger_acc.py), [`lean/PosTaggerAcc.lean`](lean/PosTaggerAcc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Semih Yumusak, Erdogan Dogdu, Halife Kodaz ([arXiv:2612.02391](https://arxiv.org/abs/2612.02391), *Tagging Accuracy Analysis on Part-of-Speech Taggers*) study Tagging Accuracy Analysis on Part-of-Speech Taggers.

## Our Verified Contribution

1. **Universal POS-evaluation count conservation proving correct plus misclassified tokens (`nOk + nErr = nTok`) bounds correct tags (`nOk <= nTok`) and uniquely fixes error count (`nErr = nTok - nOk`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Part-of-Speech Tagger Token-Accuracy Exact Partition Conservation) (Python `0/0/0`, `f08bb7d8103ba800`):** exact-Q/integer verification.
