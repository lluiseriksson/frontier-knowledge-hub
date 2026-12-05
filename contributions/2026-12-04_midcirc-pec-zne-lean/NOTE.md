# Unified Probabilistic Error Cancellation and Zero-Noise Extrapolation for Mid-Circuit Quantum Measurements: Constructive Lean 4 Universal Hybrid MCM-Mitigation Budget proving total mid-circuit readout error mitigation budget `mTot` decomposed into exact probabilistic measurement-cancellation share `1 <= mPec` and unitary noise-scaled ZNE share `1 <= mZne` (`mPec + mZne = mTot`) satisfies `2 <= mTot`, `mPec < mTot`, and `mTot - mPec = mZne`.

- **Original Paper:** Hyunseong Jang, Hwan-Seop Yeo, Jiman Choi et al., [arXiv:2611.41265](https://arxiv.org/abs/2611.41265)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1cc2d975167ce8b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_midcirc_pec_zne.py`](src/verify_midcirc_pec_zne.py), [`lean/MidcircPecZne.lean`](lean/MidcircPecZne.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyunseong Jang, Hwan-Seop Yeo, Jiman Choi et al. ([arXiv:2611.41265](https://arxiv.org/abs/2611.41265), *Unified Probabilistic Error Cancellation and Zero-Noise Extrapolation for Mid-Circuit Quantum Measurements*) study Unified Probabilistic Error Cancellation and Zero-Noise Extrapolation for Mid-Circuit Quantum Measurements.

## Our Verified Contribution

1. **Universal Hybrid MCM-Mitigation Budget proving total mid-circuit readout error mitigation budget `mTot` decomposed into exact probabilistic measurement-cancellation share `1 <= mPec` and unitary noise-scaled ZNE share `1 <= mZne` (`mPec + mZne = mTot`) satisfies `2 <= mTot`, `mPec < mTot`, and `mTot - mPec = mZne`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unified Mid-Circuit Measurement PEC + Zero-Noise Extrapolation Mitigation Split) (Python `0/0/0`, `1cc2d975167ce8b9`):** exact-Q/integer verification.
