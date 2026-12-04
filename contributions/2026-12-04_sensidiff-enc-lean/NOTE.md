# SensiDiff: Distilling Structured Text Comparison into Encoder Models: Constructive Lean 4 Universal Structured-Diff Equivalence proving total edit count `ins + dels + subs = 0` holds if and only if insertions, deletions, and substitutions all vanish (`ins = 0 ∧ dels = 0 ∧ subs = 0`)

- **Original Paper:** Jannis Vamvas, Michelle Wastl, Rico Sennrich, [arXiv:2612.05725](https://arxiv.org/abs/2612.05725)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cbc8560ae65cd85f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sensidiff_enc.py`](src/verify_sensidiff_enc.py), [`lean/SensidiffEnc.lean`](lean/SensidiffEnc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jannis Vamvas, Michelle Wastl, Rico Sennrich ([arXiv:2612.05725](https://arxiv.org/abs/2612.05725), *SensiDiff: Distilling Structured Text Comparison into Encoder Models*) study SensiDiff: Distilling Structured Text Comparison into Encoder Models.

## Our Verified Contribution

1. **Universal Structured-Diff Equivalence proving total edit count `ins + dels + subs = 0` holds if and only if insertions, deletions, and substitutions all vanish (`ins = 0 ∧ dels = 0 ∧ subs = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SensiDiff Structured Text-Comparison Edit-Distance Zero Characterization) (Python `0/0/0`, `cbc8560ae65cd85f`):** exact-Q/integer verification.
