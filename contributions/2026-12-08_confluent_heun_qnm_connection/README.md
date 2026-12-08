# Research Pack: arXiv:2612.10931 (`ConfluentHeunQnmConnection`)

- **Paper:** `arXiv:2612.10931` (`gr-qc`)
- **Title:** A confluent Heun connection formula for isolating scalar quasinormal frequencies in Schwarzschild spacetime
- **Authors:** Davide Batic, Denys Dutykh, Alexandre G M Schmidt
- **Sweep / Cycle:** `SW=19954` / `Cycle #1947` / `OPP-2026-12-08-19984`

## Summary of Exact-Q & Constructive Lean Content
We formalize the analytic isolation bounds, Wronskian approximations, and Frobenius connection algebra from the confluent Heun Schwarzschild quasinormal frequency study (`accessorycurve`, `FrameGL`, `GLBN`): the uniform parameter window $\varepsilon \in [0, 10^{-3}]$ isolating the unique simple connection zero in $\frac{2}{5} < t < \frac{69}{70} + \frac{\varepsilon}{2} \le \frac{1973}{2000} < 1$, exact Wronskian antisymmetry $p q' - p' q$ vanishing on proportional Frobenius bases, holomorphic cancellation numerator $\Phi - \kappa S$ at $\varepsilon = \beta + N = 0$ with $\kappa = \frac{p_N}{N!}$, and convergent three-term Schwarzschild confluent Heun coefficients in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_confluent_heun_qnm_connection.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/ConfluentHeunQnmConnection.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
