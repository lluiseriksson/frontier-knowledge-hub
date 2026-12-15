# formal-papers-2026: Outer Approximation for Nonsmooth Convex MINLP (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wei-Liu-Zeng), [github:google-deepmind/formal-papers-2026/2602.04122](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04122)
- **Date (UTC):** 2026-12-15T14:44:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`59ec1ca9c1ae865b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_outer_approx_nonsmooth_minlp.py`](src/verify_gdm_outer_approx_nonsmooth_minlp.py), [`lean/GdmOuterApproxNonsmoothMinlp.lean`](lean/GdmOuterApproxNonsmoothMinlp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04122](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04122)) formalizes Wei, Liu, and Zeng's outer approximation algorithms for nonsmooth convex MINLP problems in Lean 4.

## Our Verified Contribution

1. **Universal Subgradient-Cutting-Plane MINLP Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Nonsmooth Convex MINLP Audit (Python `0/0/0`, `59ec1ca9c1ae865b`):** exact rational/integer audit.
