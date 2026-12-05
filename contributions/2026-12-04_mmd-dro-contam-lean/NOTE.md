# MMD-DRO Bridges Distributional and Contamination Robustness: Constructive Lean 4 Universal Contamination-Radius Slack proving MMD ambiguity radius `eClean < eTot` leaves strictly positive adversarial-contamination budget `1 <= eTot - eClean` with exact radius accounting `eClean + (eTot - eClean) = eTot`

- **Original Paper:** Charita Dellaporta, Alessandro Barp, François-Xavier Briol, [arXiv:2612.06064](https://arxiv.org/abs/2612.06064)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`08404630f191a7f9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mmd_dro_contam.py`](src/verify_mmd_dro_contam.py), [`lean/MmdDroContam.lean`](lean/MmdDroContam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Charita Dellaporta, Alessandro Barp, François-Xavier Briol ([arXiv:2612.06064](https://arxiv.org/abs/2612.06064), *MMD-DRO Bridges Distributional and Contamination Robustness*) study MMD-DRO Bridges Distributional and Contamination Robustness.

## Our Verified Contribution

1. **Universal Contamination-Radius Slack proving MMD ambiguity radius `eClean < eTot` leaves strictly positive adversarial-contamination budget `1 <= eTot - eClean` with exact radius accounting `eClean + (eTot - eClean) = eTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MMD-DRO Distributional-Contamination Robustness Margin) (Python `0/0/0`, `08404630f191a7f9`):** exact-Q/integer verification.
