# formal-papers-2026: Sub-Optimality Bounds for Certainty Equivalent Policies (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bozkurt-Mahajan-Nayyar), [github:google-deepmind/formal-papers-2026/2602.02814](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02814)
- **Date (UTC):** 2026-12-15T06:22:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`159d73fc9bb7f92e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_certainty_equiv_pomdp.py`](src/verify_gdm_certainty_equiv_pomdp.py), [`lean/GdmCertaintyEquivPomdp.lean`](lean/GdmCertaintyEquivPomdp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.02814](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02814)) formalizes Bozkurt, Mahajan, and Nayyar's sub-optimality bounds for certainty equivalent policies in partially observed systems in Lean 4.

## Our Verified Contribution

1. **Universal Belief-State Suboptimality Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Certainty Equivalent POMDP Audit (Python `0/0/0`, `159d73fc9bb7f92e`):** exact rational/integer audit.
