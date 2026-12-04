# A True Arbitrary Waveform Programmable Pulsed NMR and NQR Setup for Undergraduate Instruction: Constructive Lean 4 Universal spin-echo pulse-sequence timing conservation proving `t90 + tau + t180 + tau = t90 + t180 + 2 * tau` and strictly dominates the inter-pulse delay `2 * tau` whenever `t90 + t180 >= 1`

- **Original Paper:** Dante Ratchev, Shivjeet Chanan, Eugene V. Colla, Russell W. Giannetta, [arXiv:2612.02897](https://arxiv.org/abs/2612.02897)
- **Date (UTC):** 2026-12-04T02:34:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c6b8ccf8c6f7ca1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nmr_nqr_pulse_phase.py`](src/verify_nmr_nqr_pulse_phase.py), [`lean/NmrNqrPulsePhase.lean`](lean/NmrNqrPulsePhase.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dante Ratchev, Shivjeet Chanan, Eugene V. Colla, Russell W. Giannetta ([arXiv:2612.02897](https://arxiv.org/abs/2612.02897), *A True Arbitrary Waveform Programmable Pulsed NMR and NQR Setup for Undergraduate Instruction*) study A True Arbitrary Waveform Programmable Pulsed NMR and NQR Setup for Undergraduate Instruction.

## Our Verified Contribution

1. **Universal spin-echo pulse-sequence timing conservation proving `t90 + tau + t180 + tau = t90 + t180 + 2 * tau` and strictly dominates the inter-pulse delay `2 * tau` whenever `t90 + t180 >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Programmable Pulsed NMR/NQR Hahn Spin-Echo Sequence Duration Identity) (Python `0/0/0`, `c6b8ccf8c6f7ca1b`):** exact-Q/integer verification.
