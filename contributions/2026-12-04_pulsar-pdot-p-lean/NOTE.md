# On the Position of Radio Pulsars with High-Energy Emission in the $\dot{P}$--$P$ Diagram and Their Evolution: Constructive Lean 4 Universal Dipole Spin-Down Field Ordering proving for fixed positive period `1 <= p`, higher spin-down rate `pdot1 < pdot2` strictly raises dipole magnetic-field proxy `p * pdot1 < p * pdot2` (`B_s^2 ~ P * Pdot`) by exact gap `p * (pdot2 - pdot1)`.

- **Original Paper:** I. F. Malov, M. A. Timirkeeva, [arXiv:2612.05387](https://arxiv.org/abs/2612.05387)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a56e3b96be01e06`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pulsar_pdot_p.py`](src/verify_pulsar_pdot_p.py), [`lean/PulsarPdotP.lean`](lean/PulsarPdotP.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

I. F. Malov, M. A. Timirkeeva ([arXiv:2612.05387](https://arxiv.org/abs/2612.05387), *On the Position of Radio Pulsars with High-Energy Emission in the $\dot{P}$--$P$ Diagram and Their Evolution*) study On the Position of Radio Pulsars with High-Energy Emission in the $\dot{P}$--$P$ Diagram and Their Evolution.

## Our Verified Contribution

1. **Universal Dipole Spin-Down Field Ordering proving for fixed positive period `1 <= p`, higher spin-down rate `pdot1 < pdot2` strictly raises dipole magnetic-field proxy `p * pdot1 < p * pdot2` (`B_s^2 ~ P * Pdot`) by exact gap `p * (pdot2 - pdot1)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Radio-Pulsar Surface Magnetic-Field Proxy P*Pdot Monotonicity) (Python `0/0/0`, `5a56e3b96be01e06`):** exact-Q/integer verification.
