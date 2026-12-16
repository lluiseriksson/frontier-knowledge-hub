# formal-papers-2026: Two Friendly Proofs of the Berry-Esseen Theorem (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Vershynin), [github:google-deepmind/formal-papers-2026/2602.06234](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06234)
- **Date (UTC):** 2026-12-16T06:57:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f2bf8c489047d8f9`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_berry_esseen_friendly.py`](src/verify_gdm_berry_esseen_friendly.py), [`lean/GdmBerryEsseenFriendly.lean`](lean/GdmBerryEsseenFriendly.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06234](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06234)) formalizes Vershynin's two friendly proofs of the Berry-Esseen theorem in Lean 4.

## Our Verified Contribution

1. **Universal Central-Limit Rate Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Berry-Esseen Friendly Proofs Audit (Python `0/0/0`, `f2bf8c489047d8f9`):** exact rational/integer audit.
