# Sweep #15290 — Cubic Threefold Prym and Universal Codimension-2 Cycle (`arXiv:2509.06013`, Cycle #1288)

- **Date:** 2026-12-07
- **Paper:** *Universal codimension two cycle on a very general cubic threefold*, `arXiv:2509.06013` (`math.AG`)
- **Contribution:** [#14292 — `contributions/2026-12-07_banerjee_cubic_threefold_prym/NOTE.md`](../contributions/2026-12-07_banerjee_cubic_threefold_prym/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15320` | **Lemma ID:** `LEM-2026-12-07-333316647`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`43/43` exact checks, SHA-256 `08d26d57...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `08d26d57`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Jacobian ring Hilbert dimensions [1,5,10,10,5,1], Griffiths h^{2,1}=5, Betti numbers, and Chern adjunction c(T_X) giving chi_top(X) = 3*(-2) = -6.
Checked Riemann-Hurwitz plane quintic Prym dimension 11-6=5, Poincare 5!=120 / 4!=24, and Mumford-Roitman degree gap n^2(n-1)>0 for n>=2.
Formalized 20 zero-axiom Lean 4.36.0 theorems covering Chern adjunction, Betti/Euler identity, Riemann-Hurwitz Prym dimension, and Mumford-Roitman polynomial identities.
