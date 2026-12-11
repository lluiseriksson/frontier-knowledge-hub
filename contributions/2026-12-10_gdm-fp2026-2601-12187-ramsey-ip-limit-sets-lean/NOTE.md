# formal-papers-2026: Sets of Ramsey-limit points and IP-limit points (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Filipow-Kwela et al.), [github:google-deepmind/formal-papers-2026/2601.12187](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12187)
- **Date (UTC):** 2026-12-11T07:17:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c6216d84b7cbf44`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ramsey_ip_limit_sets.py`](src/verify_gdm_ramsey_ip_limit_sets.py), [`lean/GdmRamseyIpLimitSets.lean`](lean/GdmRamseyIpLimitSets.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12187](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12187)) formalizes Filipow, Kwela et al.'s characterization of Ramsey-limit and IP-limit point sets in Lean 4.

## Our Verified Contribution

1. **Universal Hindman-Ideal Cluster Point Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Ramsey IP-Limit Audit (Python `0/0/0`, `8c6216d84b7cbf44`):** exact rational/integer audit.
