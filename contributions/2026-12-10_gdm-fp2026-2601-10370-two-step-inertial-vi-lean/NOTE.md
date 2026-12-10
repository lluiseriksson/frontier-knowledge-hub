# formal-papers-2026: Two-Step Inertial Method for Variational Inequalities in Hilbert Spaces (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Peng-Luo-Adamu), [github:google-deepmind/formal-papers-2026/2601.10370](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10370)
- **Date (UTC):** 2026-12-10T06:55:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`651bdbafcaabac6a`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_two_step_inertial_vi.py`](src/verify_gdm_two_step_inertial_vi.py), [`lean/GdmTwoStepInertialVi.lean`](lean/GdmTwoStepInertialVi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10370](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10370)) formalizes Peng, Luo, and Adamu's two-step inertial variational inequality method in Hilbert spaces in Lean 4.

## Our Verified Contribution

1. **Universal Pseudomonotone Lyapunov Contraction Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Two-Step Inertial VI Audit (Python `0/0/0`, `651bdbafcaabac6a`):** exact rational/integer audit.
