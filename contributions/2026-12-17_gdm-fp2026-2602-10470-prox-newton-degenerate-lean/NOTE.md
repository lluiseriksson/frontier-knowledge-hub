# formal-papers-2026: Superlinear Convergence of Proximal Newton-Like Methods (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Lee-Wright), [github:google-deepmind/formal-papers-2026/2602.10470](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10470)
- **Date (UTC):** 2026-12-17T12:46:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0da0a17f47d6df24`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_prox_newton_degenerate.py`](src/verify_gdm_prox_newton_degenerate.py), [`lean/GdmProxNewtonDegenerate.lean`](lean/GdmProxNewtonDegenerate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10470](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10470)) formalizes Lee and Wright's superlinear convergence of proximal Newton-like methods to degenerate solutions in Lean 4.

## Our Verified Contribution

1. **Universal Proximal-Newton Degenerate-Rate Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Proximal Newton Degenerate Audit (Python `0/0/0`, `0da0a17f47d6df24`):** exact rational/integer audit.
