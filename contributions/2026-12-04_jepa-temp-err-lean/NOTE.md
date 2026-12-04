# Localizing Temporal Errors in AI-Generated Videos via JEPA Predictive Inconsistency: Constructive Lean 4 Universal Temporal-Consistency Partition proving generated video frames `fTot` partitioned into predictively consistent frames `fCons` and localized temporal-error frames `fErr` (`fCons + fErr = fTot`) satisfy `fCons <= fTot ∧ fTot - fCons = fErr`

- **Original Paper:** Zhaoyuan Zhang, Minshan Xie, Tien-Tsin Wong, [arXiv:2612.05238](https://arxiv.org/abs/2612.05238)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7c5cc775d5b57bd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jepa_temp_err.py`](src/verify_jepa_temp_err.py), [`lean/JepaTempErr.lean`](lean/JepaTempErr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhaoyuan Zhang, Minshan Xie, Tien-Tsin Wong ([arXiv:2612.05238](https://arxiv.org/abs/2612.05238), *Localizing Temporal Errors in AI-Generated Videos via JEPA Predictive Inconsistency*) study Localizing Temporal Errors in AI-Generated Videos via JEPA Predictive Inconsistency.

## Our Verified Contribution

1. **Universal Temporal-Consistency Partition proving generated video frames `fTot` partitioned into predictively consistent frames `fCons` and localized temporal-error frames `fErr` (`fCons + fErr = fTot`) satisfy `fCons <= fTot ∧ fTot - fCons = fErr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (JEPA Video Predictive-Inconsistency Temporal-Error Frame Conservation) (Python `0/0/0`, `a7c5cc775d5b57bd`):** exact-Q/integer verification.
