# AUTOEMBED: Can Coding Agents Train Text Embedding Models?: Constructive Lean 4 Universal best-checkpoint monotonicity proving keeping the running maximum over candidate embedding runs `s1, s2` never regresses below the previous best (`b <= max b s1` and `max b s1 <= max (max b s1) s2`)

- **Original Paper:** Adnan El Assadi, Isaac Chung, Deep Shah, [arXiv:2612.01133](https://arxiv.org/abs/2612.01133)
- **Date (UTC):** 2026-12-04T09:45:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5144d56f9727d701`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_autoembed_train_run.py`](src/verify_autoembed_train_run.py), [`lean/AutoembedTrainRun.lean`](lean/AutoembedTrainRun.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adnan El Assadi, Isaac Chung, Deep Shah ([arXiv:2612.01133](https://arxiv.org/abs/2612.01133), *AUTOEMBED: Can Coding Agents Train Text Embedding Models?*) study AUTOEMBED: Can Coding Agents Train Text Embedding Models?.

## Our Verified Contribution

1. **Universal best-checkpoint monotonicity proving keeping the running maximum over candidate embedding runs `s1, s2` never regresses below the previous best (`b <= max b s1` and `max b s1 <= max (max b s1) s2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AUTOEMBED Iterative Coding-Agent Best-Score Monotonicity) (Python `0/0/0`, `5144d56f9727d701`):** exact-Q/integer verification.
