# formal-papers-2026: Exact Solution of (2+1)D Damping Forcing Coupled Burgers via Darboux (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chatterjee-Pal et al.), [github:google-deepmind/formal-papers-2026/2601.13634](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13634)
- **Date (UTC):** 2026-12-13T02:29:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c335c1cc62ce442f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_darboux_coupled_burgers.py`](src/verify_gdm_darboux_coupled_burgers.py), [`lean/GdmDarbouxCoupledBurgers.lean`](lean/GdmDarbouxCoupledBurgers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.13634](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13634)) formalizes Chatterjee, Pal et al.'s Darboux transformation exact solutions for (2+1)D coupled Burgers equations in Lean 4.

## Our Verified Contribution

1. **Universal Cole-Hopf Darboux Soliton Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Darboux Coupled Burgers Audit (Python `0/0/0`, `c335c1cc62ce442f`):** exact rational/integer audit.
