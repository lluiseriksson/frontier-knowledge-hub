# Research Pack: arXiv:2612.10986 (`ThermalQfiStaticCorrelatorEnvelopes`)

- **Paper:** `arXiv:2612.10986` (`quant-ph`)
- **Title:** Thermal Envelopes for Quantum Fisher Information: Static-Correlator Bounds and Thermodynamic Applications
- **Authors:** Simin Huo
- **Sweep / Cycle:** `SW=19933` / `Cycle #1926` / `OPP-2026-12-08-19963`

## Summary of Exact-Q & Constructive Lean Content
We formalize the exact quantum-statistical correlator inequalities and static-correlator envelopes for thermal Quantum Fisher Information (QFI): marginal ordering $\mathrm{Var}_Q \le \frac{1}{4}\mathcal{F}_Q \le \mathrm{Var}_\beta F(s_A) \le \min\{\mathrm{Var}_\beta, 3 \mathrm{Var}_Q\}$ with variance decomposition $v_Q = v - c$, exact hyperbolic static-correlator evaluations $(\psi(u), \zeta(u), \phi(u)) = (\frac{\tanh u}{u}, \frac{u}{\tanh u}\dots)$ at rational exponential nodes $e^{2u} = r \in \mathbb{Q}_{>1}$, strict ordering of the joint lower kernel $r < \Lambda(r) < 3r$ on $(0, \frac{1}{3})$ with $\Lambda''(\frac{1}{3}^-) = \frac{2880}{7}$, and convex-hull two-point attainment inequalities in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_thermal_qfi_static_correlator_envelopes.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/ThermalQfiStaticCorrelatorEnvelopes.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
