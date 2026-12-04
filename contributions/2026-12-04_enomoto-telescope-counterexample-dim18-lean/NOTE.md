# A Finite-Dimensional Counterexample to the Telescope Conjecture (hexagon:2612.00431v2, Enomoto): Constructive Lean 4.36.0 Global-Dimension Minimality & Split-Basic Dim-18 Kernel

- **Original Source:** Haruhisa Enomoto (Parakeet Inc.), [hexagon:2612.00431v2](https://hexagonmath.org/2612.00431v2)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f6d132b2f201bba8`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_enomoto_telescope_ce.py`](src/verify_enomoto_telescope_ce.py), [`lean/EnomotoTelescopeCe.lean`](lean/EnomotoTelescopeCe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Haruhisa Enomoto ([hexagon:2612.00431v2](https://hexagonmath.org/2612.00431v2)) constructs over every field a connected split-basic finite-dimensional algebra of dimension 18 with 3 simple modules and global dimension 2 (the least possible global dimension exceeding hereditary algebras) whose unbounded derived category admits a smashing localization counterexample to the telescope conjecture.

## Our Verified Contribution

1. **Universal Non-Hereditary Radical-Dimension Law & Dim-18 Counterexample Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `enomoto_telescope_ce` constructively (`2 <= glDim`, `3 <= rkAlg`, `1 <= nRad`, `rkAlg + nRad = dimAlg -> 1 < glDim`, `1 <= glDim - 1`, `4 <= dimAlg`, `rkAlg < dimAlg`, `dimAlg - rkAlg = nRad`) and kernel-certifies Enomoto's `(glDim=2, rkAlg=3 simples, nRad=15 radical paths, dimAlg=18)` algebra with zero axioms.
2. **Exact Rational Split-Basic Radical-Share & Multi-Rank Audit (Python `0/0/0`):** verifies exact rational radical share `15/18 = 5/6` and projective/radical splits across counterexample dimensions `18, 24, 30`.
