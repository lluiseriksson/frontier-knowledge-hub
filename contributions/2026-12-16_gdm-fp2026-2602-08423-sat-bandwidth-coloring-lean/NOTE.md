# formal-papers-2026: SAT Encodings for Bandwidth Coloring (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Nguyen-VanKieu-VanTo), [github:google-deepmind/formal-papers-2026/2602.08423](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08423)
- **Date (UTC):** 2026-12-16T19:25:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a604c1bf9f99e09`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_sat_bandwidth_coloring.py`](src/verify_gdm_sat_bandwidth_coloring.py), [`lean/GdmSatBandwidthColoring.lean`](lean/GdmSatBandwidthColoring.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.08423](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08423)) formalizes Nguyen, Van Kieu, and Van To's systematic design study of SAT encodings for bandwidth coloring in Lean 4.

## Our Verified Contribution

1. **Universal Bandwidth-Coloring Clause Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q SAT Bandwidth Coloring Audit (Python `0/0/0`, `8a604c1bf9f99e09`):** exact rational/integer audit.
