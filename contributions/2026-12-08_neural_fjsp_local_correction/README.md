# Research Pack: arXiv:2612.11039 (`NeuralFjspLocalCorrection`)

- **Paper:** `arXiv:2612.11039` (`math.OC`)
- **Title:** Local Correction Mitigates Neural Constructive Suboptimality in Flexible Job-Shop Scheduling
- **Authors:** Haijun Zou, Ruisong Zhou, Zaiwen Wen
- **Sweep / Cycle:** `SW=19926` / `Cycle #1919` / `OPP-2026-12-08-19956`

## Summary of Exact-Q & Constructive Lean Content
We formalize the exact analytical core of the Local-Correction / PIPS mechanism for neural constructive Flexible Job-Shop Scheduling: the factor-2 separation between the neural transition threshold $q^\dagger = \frac{d_2}{2 d_1}$ and equilibrium threshold $Q^* = \frac{d_2}{d_1}$, the logistic sensitivity identity $\frac{1}{4} - q(1-q) = (q - \frac{1}{2})^2 \ge 0$, antisymmetry and strict monotonicity of the rational potential kernel $H_{\mathrm{rat}}(q) = -\frac{1}{q} + \frac{1}{1-q} = \frac{2q-1}{q(1-q)}$ and odds kernel $R(q) = \frac{q}{1-q}$ on $(0,1)$, the PIPS update drift $\dot z = \eta_{\mathrm{pips}}(\rho - p)$ sign law and difference contraction, rational Gibbs simplex conservation $\sum_i \pi_i = 1$, and positivity/monotonicity of the constructive decrease factor $\kappa_{\mathrm{dec}} = \frac{d_2}{2}(1 - \bar\xi)$ in pure-stdlib exact `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_neural_fjsp_local_correction.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/NeuralFjspLocalCorrection.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
