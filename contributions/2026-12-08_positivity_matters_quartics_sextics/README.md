# When Positivity Matters III: Two Quartics and Two Sextics (`arXiv:2612.11539`)

Pure-stdlib exact rational distance-energy verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of signed vs positive equilibrium distance potentials (arXiv:2612.11539):

- Strict conditional negative definiteness `I(tau) < 0` on zero-mass measures `sum tau_i = 0`, exact quadratic expansion `I(nu + tau) = I(nu) + 2 <U_nu, tau> + I(tau)`, and concavity `I(bar nu) > (1/m) sum I(nu_i)`.
- Ordering inequalities on Fermat curves `x^4+y^4 <= x^4+x^2y^2+y^4 <= (x^2+y^2)^2` and rendezvous bounds `min U_mu <= r <= max U_mu`.

## Files
- `verify_positivity_matters_quartics_sextics.py` — pure-stdlib zero-float distance energy verifier.
- `lean/PositivityMattersQuarticsSextics.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
