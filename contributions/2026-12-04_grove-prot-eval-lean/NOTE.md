# GROVE: Rethinking Evaluation of Function-Conditioned Protein Design -- Target Specificity or Reference Overlap?: Constructive Lean 4 Universal Design-Specificity Decomposition proving that partitioning functional protein hits `nHit = nRefOv + nNovSpec` inside `nHit + nMiss = nTot` satisfies `nRefOv + nNovSpec + nMiss = nTot ∧ nNovSpec <= nHit`

- **Original Paper:** Leandro Yu Jin Liang, Bin Feng, Zi-Ang Ma, Jingyu Liu, Ming Zhang, [arXiv:2612.05134](https://arxiv.org/abs/2612.05134)
- **Date (UTC):** 2026-12-04T19:00:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`229259078fe8b0be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grove_prot_eval.py`](src/verify_grove_prot_eval.py), [`lean/GroveProtEval.lean`](lean/GroveProtEval.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leandro Yu Jin Liang, Bin Feng, Zi-Ang Ma, Jingyu Liu, Ming Zhang ([arXiv:2612.05134](https://arxiv.org/abs/2612.05134), *GROVE: Rethinking Evaluation of Function-Conditioned Protein Design -- Target Specificity or Reference Overlap?*) study GROVE: Rethinking Evaluation of Function-Conditioned Protein Design -- Target Specificity or Reference Overlap?.

## Our Verified Contribution

1. **Universal Design-Specificity Decomposition proving that partitioning functional protein hits `nHit = nRefOv + nNovSpec` inside `nHit + nMiss = nTot` satisfies `nRefOv + nNovSpec + nMiss = nTot ∧ nNovSpec <= nHit` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GROVE Function-Conditioned Protein Design Specificity-vs-Overlap Decomposition) (Python `0/0/0`, `229259078fe8b0be`):** exact-Q/integer verification.
