# Research Pack: arXiv:2612.11010 (`UltraparabolicGehringIntegrability`)

- **Paper:** `arXiv:2612.11010` (`math.AP`)
- **Title:** Higher gradient integrability for nonlinear ultraparabolic equations
- **Authors:** Francesca Anceschi, Jessica Guerand, Teresa Isernia
- **Sweep / Cycle:** `SW=19934` / `Cycle #1927` / `OPP-2026-12-08-19964`

## Summary of Exact-Q & Constructive Lean Content
We formalize the structural exponents, Caccioppoli energy bounds, and Gehring-Vitali covering estimates of Anceschi, Guerand, and Isernia for weak solutions to nonlinear ultraparabolic kinetic equations: the kinetic Poincaré exponent $p = \frac{2Q + 4}{Q + 4} = 2 - \frac{4}{Q + 4} \in (1, 2)$ and its strict monotonicity in the homogeneous dimension $Q$, the Caccioppoli factor $13 \left(\frac{C_1^2 \Lambda^4}{(r-\rho)^2} + \Lambda^4 + \frac{C_0 \Lambda}{\rho(r-\rho)} + \Lambda\right)$, the Vitali $5 r_i$ cylinder enlargement bound, and the ellipticity/hypoellipticity structural threshold $\Delta > 2 c^2$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_ultraparabolic_gehring_integrability.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/UltraparabolicGehringIntegrability.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
