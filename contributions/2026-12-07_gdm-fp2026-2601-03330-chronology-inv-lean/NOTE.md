# formal-papers-2026: Chronology as Consistency Invariant (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Calvo-Calvo), [github:google-deepmind/formal-papers-2026/2601.03330](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03330)
- **Date (UTC):** 2026-12-07T11:28:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`65f142e9851a1fc6`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_chronology_invariant.py`](src/verify_gdm_chronology_invariant.py), [`lean/GdmChronologyInvariant.lean`](lean/GdmChronologyInvariant.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.03330](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03330)) formalizes Anherutowa Calvo and Dante K. Calvo's chronology consistency invariant in composable systems in Lean 4.

## Our Verified Contribution

1. **Universal Monotonic Event-Order Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Chronology Consistency Audit (Python `0/0/0`, `65f142e9851a1fc6`):** exact-Q/integer verification.
