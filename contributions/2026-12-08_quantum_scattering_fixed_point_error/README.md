# Research Pack: arXiv:2612.11020 (`QuantumScatteringFixedPointError`)

- **Paper:** `arXiv:2612.11020` (`quant-ph`)
- **Title:** Fault-tolerant quantum simulation of diatomic molecule--surface reactive scattering on fitted potential energy surfaces
- **Authors:** Yingjian Liu, César Feniou, Emiel Koridon, Jordi Tura, Stefano Polla
- **Sweep / Cycle:** `SW=19930` / `Cycle #1923` / `OPP-2026-12-08-19960`

## Summary of Exact-Q & Constructive Lean Content
We formalize the reversible fixed-point arithmetic and Strang-Trotter error bounds establishing end-to-end accuracy for quantum reactive scattering simulation: truncated fixed-point multiplication (`lemma:trunc_mult`) $|x y - 2^{-l} \widehat p| \le (q + 1) 2^{-l}$ with $q = \min(n_x, l - 1)$, non-restoring binary division (`lemma:division`) satisfying $0 \le \frac{A}{B} - 2^{-n} \lfloor 2^n A/B \rfloor < 2^{-n}$, second-order Strang-Trotter error scaling $t \delta_V + \frac{t \Delta t^2}{12} \alpha_2[\widetilde V] + \epsilon$, and the phase-gradient register bitwidth inequality $2^{b_T} \ge \frac{2\pi n}{\eta_T}$ in pure-stdlib exact `Fraction`/binary arithmetic Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_quantum_scattering_fixed_point_error.py` — Pure-stdlib zero-float exact rational & binary circuit verifier.
- `lean/QuantumScatteringFixedPointError.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
