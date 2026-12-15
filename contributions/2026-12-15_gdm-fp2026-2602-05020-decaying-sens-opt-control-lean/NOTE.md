# formal-papers-2026: Decaying Sensitivity in Nonlinear Optimal Control (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Grune-Sperl), [github:google-deepmind/formal-papers-2026/2602.05020](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05020)
- **Date (UTC):** 2026-12-15T21:20:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96433ed84f5e993a`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_decaying_sens_opt_control.py`](src/verify_gdm_decaying_sens_opt_control.py), [`lean/GdmDecayingSensOptControl.lean`](lean/GdmDecayingSensOptControl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05020](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05020)) formalizes Grune and Sperl's decaying sensitivity of the zero solution for nonlinear optimal control in Lean 4.

## Our Verified Contribution

1. **Universal Turnpike-Sensitivity Decay Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Decaying Sensitivity Optimal Control Audit (Python `0/0/0`, `96433ed84f5e993a`):** exact rational/integer audit.
