# formal-papers-2026: Solid-Fuel Ramjet Dynamic Mode Adaptive Control (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Oveissi-Khokhar-Hanquist-Goel), [github:google-deepmind/formal-papers-2026/2601.02429](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02429)
- **Date (UTC):** 2026-12-07T05:22:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`791ad3c1a1c1fce2`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ramjet_dmd_control.py`](src/verify_gdm_ramjet_dmd_control.py), [`lean/GdmRamjetDmdControl.lean`](lean/GdmRamjetDmdControl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.02429](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02429)) formalizes Oveissi, Khokhar, Hanquist, and Goel's solid-fuel ramjet thrust regulation via dynamic mode adaptive control in Lean 4.

## Our Verified Contribution

1. **Universal Lyapunov Thrust-Tracking Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Ramjet Adaptive Control Audit (Python `0/0/0`, `791ad3c1a1c1fce2`):** exact-Q/integer verification.
