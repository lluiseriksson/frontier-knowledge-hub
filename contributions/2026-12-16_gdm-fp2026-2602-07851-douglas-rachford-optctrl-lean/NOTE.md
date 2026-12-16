# formal-papers-2026: Best Approximation Optimal Control and Douglas-Rachford Algorithm (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Burachik-Caldwell-Kaya-Moursi), [github:google-deepmind/formal-papers-2026/2602.07851](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07851)
- **Date (UTC):** 2026-12-16T16:50:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ca243fb6d3939ad`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_douglas_rachford_optctrl.py`](src/verify_gdm_douglas_rachford_optctrl.py), [`lean/GdmDouglasRachfordOptctrl.lean`](lean/GdmDouglasRachfordOptctrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.07851](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07851)) formalizes Burachik, Caldwell, Kaya, and Moursi's best approximation optimal control for infeasible double integrator via Douglas-Rachford in Lean 4.

## Our Verified Contribution

1. **Universal Infeasible-Control Splitting Budget (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Douglas-Rachford Optimal Control Audit (Python `0/0/0`, `4ca243fb6d3939ad`):** exact rational/integer audit.
