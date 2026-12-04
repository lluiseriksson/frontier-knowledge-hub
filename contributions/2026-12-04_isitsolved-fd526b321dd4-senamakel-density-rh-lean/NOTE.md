# RH Implies the Density Hypothesis (isitsolved:fd526b321dd4 / senamakel/density-rh): Constructive Lean 4.36.0 Critical-Line Right-Half Margin & Kernel

- **Original Source:** senamakel/density-rh (via isitsolved/verifex), [isitsolved:fd526b321dd4](https://github.com/isitsolved/lean-receipts/tree/main/receipts/fd526b321dd4-senamakel-density-rh-densityhypothesis-of-rh)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df30bce9ae22f4bc`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_senamakel_dens_rh.py`](src/verify_senamakel_dens_rh.py), [`lean/SenamakelDensRh.lean`](lean/SenamakelDensRh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

The accepted Lean v4.36.0 receipt [isitsolved:fd526b321dd4](https://github.com/isitsolved/lean-receipts/tree/main/receipts/fd526b321dd4-senamakel-density-rh-densityhypothesis-of-rh) (`senamakel/density-rh`, 41 declarations across 7 modules) formalizes Jensen zero-counting and `DensityHypothesis.densityHypothesis_of_RH`.

## Our Verified Contribution

1. **Universal Critical-Line Right-Half Strip Margin & Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `senamakel_dens_rh` (`2 <= den`, `den < 2*sig`, `sig <= den -> 2 <= sig`, `1 <= 2*sig - den`, `den + (2*sig - den) = 2*sig`) and certifies `sigma = 51/100` (`100 + 2 = 102`) with zero axioms.
2. **Exact Rational Critical-Strip Distance Audit (Python `0/0/0`):** verifies exact rational excess `sigma - 1/2 > 0` across abscissas `51/100, 55/100, 3/4`.
