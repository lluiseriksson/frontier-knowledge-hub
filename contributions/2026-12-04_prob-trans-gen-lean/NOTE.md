# Probabilistic Transformers for Generative Models: Constructive Lean 4 Universal Law-of-Total-Variance Strict Dominance proving positive aleatoric (`1 <= vAl`) and epistemic (`1 <= vEp`) components both strictly lower-bound total predictive variance `max vAl vEp < vAl + vEp` with exact recovery

- **Original Paper:** Hyunsoo Lee, Jihwan Kim, Sanghyeok Chu, Jin Young Choi, Sungsu Hur, Bohyung Han, [arXiv:2612.05810](https://arxiv.org/abs/2612.05810)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`00dd77bbb43856ac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prob_trans_gen.py`](src/verify_prob_trans_gen.py), [`lean/ProbTransGen.lean`](lean/ProbTransGen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyunsoo Lee, Jihwan Kim, Sanghyeok Chu, Jin Young Choi, Sungsu Hur, Bohyung Han ([arXiv:2612.05810](https://arxiv.org/abs/2612.05810), *Probabilistic Transformers for Generative Models*) study Probabilistic Transformers for Generative Models.

## Our Verified Contribution

1. **Universal Law-of-Total-Variance Strict Dominance proving positive aleatoric (`1 <= vAl`) and epistemic (`1 <= vEp`) components both strictly lower-bound total predictive variance `max vAl vEp < vAl + vEp` with exact recovery (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Probabilistic Transformers Aleatoric-Epistemic Variance Decomposition) (Python `0/0/0`, `00dd77bbb43856ac`):** exact-Q/integer verification.
