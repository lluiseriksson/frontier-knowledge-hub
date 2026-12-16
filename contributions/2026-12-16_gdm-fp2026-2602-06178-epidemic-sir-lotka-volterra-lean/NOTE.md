# formal-papers-2026: Optimal Control for SIR-SI and Lotka-Volterra Epidemics (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Balderrama-Dussel-de la Vega), [github:google-deepmind/formal-papers-2026/2602.06178](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06178)
- **Date (UTC):** 2026-12-16T04:29:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`005cefe0cba3594d`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_epidemic_sir_lotka_volterra.py`](src/verify_gdm_epidemic_sir_lotka_volterra.py), [`lean/GdmEpidemicSirLotkaVolterra.lean`](lean/GdmEpidemicSirLotkaVolterra.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06178](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06178)) formalizes Balderrama, Dussel, and de la Vega's optimal control strategies for SIR-SI and Lotka-Volterra epidemic dynamics in Lean 4.

## Our Verified Contribution

1. **Universal Pontryagin-Epidemic Control Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q SIR-SI Lotka-Volterra Control Audit (Python `0/0/0`, `005cefe0cba3594d`):** exact rational/integer audit.
