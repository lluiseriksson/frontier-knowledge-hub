# formal-papers-2026: Robust Assortment Optimization from Observational Data (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Lu-Han-Zhong-Zhou), [github:google-deepmind/formal-papers-2026/2602.10696](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10696)
- **Date (UTC):** 2026-12-17T15:53:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcd8aa0ea149df4b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_robust_assortment_obs.py`](src/verify_gdm_robust_assortment_obs.py), [`lean/GdmRobustAssortmentObs.lean`](lean/GdmRobustAssortmentObs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10696](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10696)) formalizes Lu, Han, Zhong, and Zhou's robust assortment optimization from observational data in Lean 4.

## Our Verified Contribution

1. **Universal Pessimistic-Assortment Value Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Robust Assortment Optimization Audit (Python `0/0/0`, `dcd8aa0ea149df4b`):** exact rational/integer audit.
