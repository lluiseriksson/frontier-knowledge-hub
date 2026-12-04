# ADLIB: Agentic Motion Adaptation on Demand for Humanoid Loco-Manipulation with Improvised Behaviors: Constructive Lean 4 Universal Whole-Body DOF Decomposition proving combining locomotion (`1 <= dLoco`), manipulation (`1 <= dManip`), and torso (`dTorso`) joints strictly expands active control dimension beyond locomotion-only `dLoco < dLoco + dManip + dTorso`

- **Original Paper:** Wontaek Kim, Daesol Cho, Jeongeun Park, Minjung Kim, Chan Lee, Jennifer G. Kim, Sehoon Ha, [arXiv:2612.05833](https://arxiv.org/abs/2612.05833)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c5d1842de4d89ad9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adlib_hum_loco.py`](src/verify_adlib_hum_loco.py), [`lean/AdlibHumLoco.lean`](lean/AdlibHumLoco.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wontaek Kim, Daesol Cho, Jeongeun Park, Minjung Kim, Chan Lee, Jennifer G. Kim, Sehoon Ha ([arXiv:2612.05833](https://arxiv.org/abs/2612.05833), *ADLIB: Agentic Motion Adaptation on Demand for Humanoid Loco-Manipulation with Improvised Behaviors*) study ADLIB: Agentic Motion Adaptation on Demand for Humanoid Loco-Manipulation with Improvised Behaviors.

## Our Verified Contribution

1. **Universal Whole-Body DOF Decomposition proving combining locomotion (`1 <= dLoco`), manipulation (`1 <= dManip`), and torso (`dTorso`) joints strictly expands active control dimension beyond locomotion-only `dLoco < dLoco + dManip + dTorso` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ADLIB Humanoid Whole-Body Loco-Manipulation DOF Partition) (Python `0/0/0`, `c5d1842de4d89ad9`):** exact-Q/integer verification.
