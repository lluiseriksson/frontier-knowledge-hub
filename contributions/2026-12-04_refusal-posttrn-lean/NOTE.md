# Tracing the Decline in Harmful-Prompt Refusal During Post-Training: Constructive Lean 4 Universal Refusal-Rate Erosion Bound proving positive post-training refusal decay `decay >= 1` with `rPost + decay = rPre` enforces `rPost < rPre`

- **Original Paper:** Gustavo A. Sandoval, [arXiv:2612.00274](https://arxiv.org/abs/2612.00274)
- **Date (UTC):** 2026-12-04T12:06:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dfbbbcac3a8fe0c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_refusal_posttrn.py`](src/verify_refusal_posttrn.py), [`lean/RefusalPosttrn.lean`](lean/RefusalPosttrn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gustavo A. Sandoval ([arXiv:2612.00274](https://arxiv.org/abs/2612.00274), *Tracing the Decline in Harmful-Prompt Refusal During Post-Training*) study Tracing the Decline in Harmful-Prompt Refusal During Post-Training.

## Our Verified Contribution

1. **Universal Refusal-Rate Erosion Bound proving positive post-training refusal decay `decay >= 1` with `rPost + decay = rPre` enforces `rPost < rPre` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Post-Training Harmful-Prompt Refusal Decline Bound) (Python `0/0/0`, `dfbbbcac3a8fe0c7`):** exact-Q/integer verification.
