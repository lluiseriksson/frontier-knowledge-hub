# Superadditivity of Entanglement Distillation with Limited Forward Classical Communication: Constructive Lean 4 Universal Split Conservation proving one-way hashing yield `rHash` and non-additive block-coding superadditive excess `1 <= rSup` (`rHash + rSup = rTot`) satisfies `rHash < nTot` and `nTot - rHash = rSup`

- **Original Paper:** Anthony M. Polloreno, [arXiv:2611.40660](https://arxiv.org/abs/2611.40660)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10ae54f39beb0bf6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_superadd_entdist.py`](src/verify_superadd_entdist.py), [`lean/SuperaddEntdist.lean`](lean/SuperaddEntdist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anthony M. Polloreno ([arXiv:2611.40660](https://arxiv.org/abs/2611.40660), *Superadditivity of Entanglement Distillation with Limited Forward Classical Communication*) study Superadditivity of Entanglement Distillation with Limited Forward Classical Communication.

## Our Verified Contribution

1. **Universal Split Conservation proving one-way hashing yield `rHash` and non-additive block-coding superadditive excess `1 <= rSup` (`rHash + rSup = rTot`) satisfies `rHash < nTot` and `nTot - rHash = rSup` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Entanglement-Distillation Superadditive Rate vs Additive Hashing Split) (Python `0/0/0`, `10ae54f39beb0bf6`):** exact-Q/integer verification.
