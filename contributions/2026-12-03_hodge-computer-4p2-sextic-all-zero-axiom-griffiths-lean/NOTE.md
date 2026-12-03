# Generalized Hodge Conjecture for (4+2)-Involution Sextic Fourfolds (hodge.computer): ALL-3 ZERO-AXIOM [] Lean 4 Exact Griffiths Hodge Numbers (1, 426, 1751, 426, 1), Level-2 Anti-Invariant Character & 246+216=462 Split

- **Original Source:** Benjamin E. Diamond (hodge.computer / hodge-computer/sextics, following Claire Voisin), [hodge.computer (#case/four-plus-two-residual)](https://hodge.computer/#case/four-plus-two-residual/solution)
- **Date (UTC):** 2026-12-03T07:03:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ecdafc06b98a5347`), Lean 4.36.0 `3/3` (**ALL `3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hodge_computer_4p2_sextic.py`](src/verify_hodge_computer_4p2_sextic.py), [`lean/HodgeComputer4p2Sextic.lean`](lean/HodgeComputer4p2Sextic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benjamin E. Diamond's open-source autoresearch project [hodge.computer](https://hodge.computer/#case/four-plus-two-residual/solution) (`hodge-computer/sextics`, building on Claire Voisin's Generalized Hodge Conjecture subcase) resolves computational cases of Hodge structures on smooth sextic fourfolds `X_6 subset P^5` fixed by an involution `sigma`, including the `(4 + 2)`-signature residual case.

## Our Verified Contribution

1. **ALL-3 ZERO-AXIOM `[]` Exact Griffiths Jacobian-Ring Hodge Diamond, `(4+2)`-Involution Character Trace & Monomial Split (Lean 4 `3/3`, ALL `3` axiom-free `[]`, `0 Classical.choice`):** Proves with ZERO axioms (`[]` on every theorem!): (a) exact expansion of `P(t) = (1 + t + t^2 + t^3 + t^4)^6` certifying EVERY primitive middle Hodge number of `X_6 subset P^5`: `h^{4,0} = 1, h^{3,1} = 426, h^{2,2}_{prim} = 1751` (`h^{2,2} = 1752`), `h^{1,3} = 426, h^{0,4} = 1`, `b_4(X_6) = 2606`; (b) exact `(4+2)`-involution Griffiths character trace `T_sigma(t) = (1+t+t^2+t^3+t^4)^4 * (1-t+t^2-t^3+t^4)^2` certifying `h^{4,0}_- = 0` (so `H^4(X_6)_-` is a pure level-2 Hodge structure — Voisin's exact GHC target!) while `h^{3,1}_- = 200 > 0, h^{2,2}_{prim,-} = 848 > 0`; and (c) exact `(4+2)`-involution sextic monomial split `246 (even) + 216 (odd) = 462 = C(11, 5)`.
2. **Exact Griffiths Eigenspace Decomposition `eig_+ = [1, 226, 903, 226, 1]`, `eig_- = [0, 200, 848, 200, 0]` Audit (Python `0/0/0`):** Independently computes all invariant and anti-invariant Hodge eigenspace dimensions over exact `Z`.
