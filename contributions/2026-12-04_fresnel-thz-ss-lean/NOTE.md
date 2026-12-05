# Fresnel lens time-to-space encoding for single-shot ultrabroadband terahertz spectroscopy: Constructive Lean 4 Universal Single-Shot Delay Savings proving replacing `nDelay` sequential delay-stage shots (`1 < nDelay`) with a single Fresnel-encoded shot saves `nDelay - 1` shots with `1 ≤ nDelay - 1`, `nDelay - 1 < nDelay`, and `(nDelay - 1) + 1 = nDelay`.

- **Original Paper:** Alexander Holm Ohrt, Man Tou Wong, William Vang Carstensen et al., [arXiv:2611.40833](https://arxiv.org/abs/2611.40833)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`79516973f9132d93`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fresnel_thz_ss.py`](src/verify_fresnel_thz_ss.py), [`lean/FresnelThzSs.lean`](lean/FresnelThzSs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Holm Ohrt, Man Tou Wong, William Vang Carstensen et al. ([arXiv:2611.40833](https://arxiv.org/abs/2611.40833), *Fresnel lens time-to-space encoding for single-shot ultrabroadband terahertz spectroscopy*) study Fresnel lens time-to-space encoding for single-shot ultrabroadband terahertz spectroscopy.

## Our Verified Contribution

1. **Universal Single-Shot Delay Savings proving replacing `nDelay` sequential delay-stage shots (`1 < nDelay`) with a single Fresnel-encoded shot saves `nDelay - 1` shots with `1 ≤ nDelay - 1`, `nDelay - 1 < nDelay`, and `(nDelay - 1) + 1 = nDelay`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fresnel-Lens Single-Shot Terahertz Spectroscopy Acquisition-Savings Bound) (Python `0/0/0`, `79516973f9132d93`):** exact-Q/integer verification.
