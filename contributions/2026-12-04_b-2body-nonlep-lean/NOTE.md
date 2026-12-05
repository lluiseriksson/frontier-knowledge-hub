# Non-leptonic two-body B decays: Constructive Lean 4 Universal QCDF Amplitude Partition proving two-body hadronic B decay amplitude weight `aTot` split into leading-power naive-factorizable amplitude `aFac` and subleading `1/m_b` hard-spectator/annihilation power term `1 <= aSub` (`aFac + aSub = aTot`) satisfies `aFac < aTot` and `aTot - aFac = aSub`.

- **Original Paper:** M. Burgos Marcos, [arXiv:2611.38769](https://arxiv.org/abs/2611.38769)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`085b061d27208609`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_b_2body_nonlep.py`](src/verify_b_2body_nonlep.py), [`lean/B2bodyNonlep.lean`](lean/B2bodyNonlep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. Burgos Marcos ([arXiv:2611.38769](https://arxiv.org/abs/2611.38769), *Non-leptonic two-body B decays*) study Non-leptonic two-body B decays.

## Our Verified Contribution

1. **Universal QCDF Amplitude Partition proving two-body hadronic B decay amplitude weight `aTot` split into leading-power naive-factorizable amplitude `aFac` and subleading `1/m_b` hard-spectator/annihilation power term `1 <= aSub` (`aFac + aSub = aTot`) satisfies `aFac < aTot` and `aTot - aFac = aSub`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Leptonic Two-Body B-Decay QCDF Factorizable-vs-Power-Correction Split) (Python `0/0/0`, `085b061d27208609`):** exact-Q/integer verification.
