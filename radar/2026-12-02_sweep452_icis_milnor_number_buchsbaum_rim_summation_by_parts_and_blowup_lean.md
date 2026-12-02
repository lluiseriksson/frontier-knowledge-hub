# Sweep #452 — An Algebraic Formula for the Milnor Number of an ICIS: Complete Lean 4 Proofs of t:main <-> p:geometric Summation-by-Parts, Blow-Up Expansion & Direct Buchsbaum-Rim Colength Audit (`arXiv:2612.00703`)

- **Date (UTC):** 2026-12-02T21:49:27Z
- **Original author(s):** Michelle F. Z. Morgado & José Seade ([arXiv:2612.00703](https://arxiv.org/abs/2612.00703))
- **Contribution:** `contributions/2026-12-02_icis-milnor-number-buchsbaum-rim-summation-by-parts-and-blowup-lean` (#435)
- **Verification:** Python `0/0/0` (`2457fc445cb66878`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Complete Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves the exact Pascal summation-by-parts equivalence between **Theorem `t:main`** (`sum (-1)^j C(r,j) e^j`) and **Proposition `p:geometric`** (`sum (-1)^j C(r-1,j) E_j`) for ALL `r >= 1`, `e_BR = e^0` telescoping & `r = 1` hypersurface reduction, the general `Int` binomial theorem & blow-up expansion (`e:main-blowup`), and a ZERO-AXIOM Artinian ICIS `(x^a, y^b)` certificate.
  - **First-Principles Buchsbaum–Rim Monomial-Colength Audit:** computes exact `Lambda(p, q)` colengths of `M = (x^{a-1}, y^b) (+) (x^a, y^{b-1})` directly from monomial ideals, extracting exact `(e^0, e^1) = (3ab - 2a - 2b + 1, (a-1)(b-1))` and confirming `e^0 - 2*e^1 = ab - 1 = mu(X, 0)` across `(2,2), (2,3), (3,3), (3,4)` (`0/0/0`).
