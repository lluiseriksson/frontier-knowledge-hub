# formal-papers-2026: Proof of a Ramanujan Machine Identity for -pi/4 (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chao Wang), [github:google-deepmind/formal-papers-2026/2601.08461](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08461)
- **Date (UTC):** 2026-12-09T22:20:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`356f8fb1abd90d6a`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ramanujan_neg_pi4.py`](src/verify_gdm_ramanujan_neg_pi4.py), [`lean/GdmRamanujanNegPi4.lean`](lean/GdmRamanujanNegPi4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.08461](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08461)) formalizes Chao Wang's exact recurrence proof of a Ramanujan Machine identity for -pi/4 in Lean 4.

## Our Verified Contribution

1. **Universal Pade-Recurrence Convergent Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Ramanujan Machine -pi/4 Audit (Python `0/0/0`, `356f8fb1abd90d6a`):** exact rational/integer audit.
