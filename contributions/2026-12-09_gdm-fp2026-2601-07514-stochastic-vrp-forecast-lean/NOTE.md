# formal-papers-2026: Data-Driven Stochastic VRP with Forecast Duration (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Matteo Garbelli), [github:google-deepmind/formal-papers-2026/2601.07514](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07514)
- **Date (UTC):** 2026-12-09T15:13:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d31b355c14df7b0`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_stochastic_vrp_forecast.py`](src/verify_gdm_stochastic_vrp_forecast.py), [`lean/GdmStochasticVrpForecast.lean`](lean/GdmStochasticVrpForecast.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07514](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07514)) formalizes Matteo Garbelli's data-driven stochastic VRP with forecast duration integration in Lean 4.

## Our Verified Contribution

1. **Universal Routing-Horizon Recourse Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Stochastic VRP Forecast Audit (Python `0/0/0`, `8d31b355c14df7b0`):** exact rational/integer audit.
