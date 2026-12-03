# Volatility of volatility and leverage under infinite-variation jumps: a square-root law: Constructive Lean 4 Universal Blumenthal-Getoor Critical-Index beta=1 Phase Transition & Ito Compensator Gap

- **Original Paper:** Yi Liu, [arXiv:2612.00542](https://arxiv.org/abs/2612.00542)
- **Date (UTC):** 2026-12-03T17:03:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a169107f92749a76`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_volvol_bg_jumps.py`](src/verify_volvol_bg_jumps.py), [`lean/VolvolBgJumps.lean`](lean/VolvolBgJumps.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Liu ([arXiv:2612.00542](https://arxiv.org/abs/2612.00542), *Volatility of volatility and leverage under infinite-variation jumps: a square-root law*) determine sharp minimax rates min(1/4, (2-beta)/4) for volatility-of-volatility and leverage under Blumenthal-Getoor jump index 0 <= beta < 2.

## Our Verified Contribution

1. **Universal Blumenthal-Getoor Critical-Index beta=1 Phase Transition & Ito Compensator Gap (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Minimax Exponent min(1/4, (2-beta)/4) Audit (Python `0/0/0`, `a169107f92749a76`):** exact-Q/integer verification.
