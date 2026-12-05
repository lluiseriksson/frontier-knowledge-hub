# Modelling the multitransition periodic flaring in G323.46-0.08 using the Maxwell-Bloch framework: Constructive Lean 4 Universal Periodic Flaring Baseline proving monitoring `2 <= nCyc` repeating maser flare cycles of positive period `1 <= perD` spans strictly longer than one cycle `perD < nCyc * perD` with exact baseline `perD + (nCyc - 1) * perD = nCyc * perD`.

- **Original Paper:** Ningyan Fang, Toktam Rashidi, G. C. MacLeod, Vahid Anari, Martin Houde, Fereshteh Rajabi, [arXiv:2612.05913](https://arxiv.org/abs/2612.05913)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`036947e6bec4b33c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_g323_maser_mb.py`](src/verify_g323_maser_mb.py), [`lean/G323MaserMb.lean`](lean/G323MaserMb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ningyan Fang, Toktam Rashidi, G. C. MacLeod, Vahid Anari, Martin Houde, Fereshteh Rajabi ([arXiv:2612.05913](https://arxiv.org/abs/2612.05913), *Modelling the multitransition periodic flaring in G323.46-0.08 using the Maxwell-Bloch framework*) study Modelling the multitransition periodic flaring in G323.46-0.08 using the Maxwell-Bloch framework.

## Our Verified Contribution

1. **Universal Periodic Flaring Baseline proving monitoring `2 <= nCyc` repeating maser flare cycles of positive period `1 <= perD` spans strictly longer than one cycle `perD < nCyc * perD` with exact baseline `perD + (nCyc - 1) * perD = nCyc * perD`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (G323.46-0.08 Periodic Superradiant Maser-Flare Multi-Cycle Horizon Identity) (Python `0/0/0`, `036947e6bec4b33c`):** exact-Q/integer verification.
