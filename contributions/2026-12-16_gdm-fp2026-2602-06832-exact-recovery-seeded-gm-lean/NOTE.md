# formal-papers-2026: Exact Recovery for Seeded Graph Matching (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Fraiman-Nisenzon), [github:google-deepmind/formal-papers-2026/2602.06832](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06832)
- **Date (UTC):** 2026-12-16T09:24:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8188d51589f10147`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_exact_recovery_seeded_gm.py`](src/verify_gdm_exact_recovery_seeded_gm.py), [`lean/GdmExactRecoverySeededGm.lean`](lean/GdmExactRecoverySeededGm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06832](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06832)) formalizes Fraiman and Nisenzon's exact recovery for seeded graph matching in Lean 4.

## Our Verified Contribution

1. **Universal Correlated-Erdos-Renyi Matching Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Seeded Graph Matching Recovery Audit (Python `0/0/0`, `8188d51589f10147`):** exact rational/integer audit.
