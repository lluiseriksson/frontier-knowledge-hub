# ToolCraft: Learning State-Changing Manipulation Skills For Robotic Tool Use: Constructive Lean 4 Universal Goal-Predicate Conservation proving satisfied post-conditions `nSat` plus remaining unsatisfied predicates `nRem` (`nSat + nRem = nTot`) enforce `nSat <= nTot ∧ nTot - nSat = nRem`

- **Original Paper:** Priyanka Mandikal, Shivin Dass, Roberto Martín-Martín, Kristen Grauman, [arXiv:2612.04995](https://arxiv.org/abs/2612.04995)
- **Date (UTC):** 2026-12-04T18:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`30f2f9c4d36f9f6e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_toolcraft_manip.py`](src/verify_toolcraft_manip.py), [`lean/ToolcraftManip.lean`](lean/ToolcraftManip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Priyanka Mandikal, Shivin Dass, Roberto Martín-Martín, Kristen Grauman ([arXiv:2612.04995](https://arxiv.org/abs/2612.04995), *ToolCraft: Learning State-Changing Manipulation Skills For Robotic Tool Use*) study ToolCraft: Learning State-Changing Manipulation Skills For Robotic Tool Use.

## Our Verified Contribution

1. **Universal Goal-Predicate Conservation proving satisfied post-conditions `nSat` plus remaining unsatisfied predicates `nRem` (`nSat + nRem = nTot`) enforce `nSat <= nTot ∧ nTot - nSat = nRem` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ToolCraft State-Changing Tool-Use Goal-Predicate Progress Conservation) (Python `0/0/0`, `30f2f9c4d36f9f6e`):** exact-Q/integer verification.
