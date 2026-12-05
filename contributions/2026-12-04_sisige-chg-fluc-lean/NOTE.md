# Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device: Constructive Lean 4 Universal Charge-Noise Attribution proving total low-frequency charge-noise spectral power `pTot` partitioned into localized individual fluctuator `1 <= pTlf` and residual 1/f background ensemble `pBg` (`pTlf + pBg = pTot`) satisfies `pBg < pTot` and `pTot - pTlf = pBg`.

- **Original Paper:** Leah Tom, John Nichol, Chris Anderson et al., [arXiv:2611.34812](https://arxiv.org/abs/2611.34812)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b6f7faf738f07473`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sisige_chg_fluc.py`](src/verify_sisige_chg_fluc.py), [`lean/SisigeChgFluc.lean`](lean/SisigeChgFluc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leah Tom, John Nichol, Chris Anderson et al. ([arXiv:2611.34812](https://arxiv.org/abs/2611.34812), *Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device*) study Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device.

## Our Verified Contribution

1. **Universal Charge-Noise Attribution proving total low-frequency charge-noise spectral power `pTot` partitioned into localized individual fluctuator `1 <= pTlf` and residual 1/f background ensemble `pBg` (`pTlf + pBg = pTot`) satisfies `pBg < pTot` and `pTot - pTlf = pBg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Si/SiGe Spin-Qubit Individual Two-Level Charge-Fluctuator Noise-Power Partition) (Python `0/0/0`, `b6f7faf738f07473`):** exact-Q/integer verification.
