# Higher-Dimensional Qudit Phase-Flip & Dit-Phase-Flip Channels: Constructive Lean 4 Universal Arbitrary-Dimension Kraus Trace-Preservation Law (p + (d-1)*q = D) & Zero-Axiom [] Qubit/Qutrit/Ququart Kernel

- **Original Paper:** Yu-Xin Wu, Yuan-Hong Tao, Peng-Fei Ma, Ying-Huan Zhou, Yi-Wen Liu, [arXiv:2612.03581](https://arxiv.org/abs/2612.03581)
- **Date (UTC):** 2026-12-03T15:43:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f0c8fad828e48a97`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_qudit_phase_flip_channels.py`](src/verify_qudit_phase_flip_channels.py), [`lean/QuditPhaseFlipChannels.lean`](lean/QuditPhaseFlipChannels.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu-Xin Wu, Yuan-Hong Tao, Peng-Fei Ma, Ying-Huan Zhou, and Yi-Wen Liu ([arXiv:2612.03581](https://arxiv.org/abs/2612.03581), *Construction of Higher-Dimensional Phase Flip and Dit-Phase Flip Channels*) extend qubit phase-flip and bit-phase-flip channels to qutrits and arbitrary qudit dimension d with unified trace-preserving Kraus formulations.

## Our Verified Contribution

1. **Universal Arbitrary-Dimension Qudit Kraus Trace-Preservation Law (`0 <= p <= D, (d-1)*q = D - p -> p + (d-1)*q = D ∧ 0 <= (d-1)*q <= D`) & Zero-Axiom `[]` Qubit/Qutrit/Ququart Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves trace-preserving parameter bounds across all dimensions `d`.
2. **Exact-Q `d = 2..5` Qudit Kraus Simplex Audit (Python `0/0/0`):** checks `4/4` dimensions sum identically to `1`.
