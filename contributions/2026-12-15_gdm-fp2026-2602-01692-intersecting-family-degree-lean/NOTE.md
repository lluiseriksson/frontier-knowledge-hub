# formal-papers-2026: l-th Largest Degree of an Intersecting Family (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Huang-Rao), [github:google-deepmind/formal-papers-2026/2602.01692](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01692)
- **Date (UTC):** 2026-12-15T02:53:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`76e5de39a22f24fa`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_intersecting_family_degree.py`](src/verify_gdm_intersecting_family_degree.py), [`lean/GdmIntersectingFamilyDegree.lean`](lean/GdmIntersectingFamilyDegree.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.01692](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01692)) formalizes Huang and Rao's bounds on the l-th largest degree of an intersecting family in Lean 4.

## Our Verified Contribution

1. **Universal Extremal-Hypergraph Degree Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Intersecting Family Degree Audit (Python `0/0/0`, `76e5de39a22f24fa`):** exact rational/integer audit.
