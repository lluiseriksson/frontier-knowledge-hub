# formal-papers-2026: Convergence Rates of Birkhoff Averages for Ergodic Flows (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Podvigin-Ryzhikov), [github:google-deepmind/formal-papers-2026/2601.21404](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21404)
- **Date (UTC):** 2026-12-14T12:08:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7491ef0dc36303df`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_birkhoff_ergodic_rates.py`](src/verify_gdm_birkhoff_ergodic_rates.py), [`lean/GdmBirkhoffErgodicRates.lean`](lean/GdmBirkhoffErgodicRates.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.21404](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21404)) formalizes Podvigin and Ryzhikov's full diapason of Birkhoff average convergence rates for ergodic flows in Lean 4.

## Our Verified Contribution

1. **Universal Ergodic-Flow Birkhoff-Rate Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Birkhoff Ergodic-Rate Audit (Python `0/0/0`, `7491ef0dc36303df`):** exact rational/integer audit.
