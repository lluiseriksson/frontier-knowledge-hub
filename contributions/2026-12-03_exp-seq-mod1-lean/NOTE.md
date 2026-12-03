# Fine statistical properties of exponential sequences modulo one: Constructive Lean 4 Universal Modular-Orbit Multiplicative Compatibility & Block Discrepancy Subadditivity

- **Original Paper:** Mark Holland, Charlie Wilson, [arXiv:2612.01574](https://arxiv.org/abs/2612.01574)
- **Date (UTC):** 2026-12-03T17:03:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ceb8675f89b4fc6`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_exp_seq_mod1.py`](src/verify_exp_seq_mod1.py), [`lean/ExpSeqMod1.lean`](lean/ExpSeqMod1.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mark Holland, Charlie Wilson ([arXiv:2612.01574](https://arxiv.org/abs/2612.01574), *Fine statistical properties of exponential sequences modulo one*) investigate fine statistical distribution properties of exponential sequences (xi * alpha^n mod 1) for alpha > 1.

## Our Verified Contribution

1. **Universal Modular-Orbit Multiplicative Compatibility & Block Discrepancy Subadditivity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Base-2/Base-3 Mod-1 Orbit & Mean Discrepancy Audit (Python `0/0/0`, `4ceb8675f89b4fc6`):** exact-Q/integer verification.
