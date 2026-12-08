# Research Pack: arXiv:2612.11197 (`InteractingQftMeasurementSchemes`)

- **Paper:** `arXiv:2612.11197` (`math-ph`)
- **Title:** Measurement Schemes for Interacting Quantum Fields
- **Authors:** Ben M. W. Graham, Kasia Rejzner
- **Sweep / Cycle:** `SW=19946` / `Cycle #1939` / `OPP-2026-12-08-19976`

## Summary of Exact-Q & Constructive Lean Content
We formalize the algebraic CCR / Weyl-operator decoupling and locality structure for interacting Fewster--Verch quantum field measurement schemes (`decoupling` in `part1.tex`): decoupled quadratic Lagrangians $L = L^{(\varphi)} + L^{(\psi)}$, symplectic orthogonality $\sigma(f \oplus 0, 0 \oplus g) = 0$ forcing exact Weyl commutativity $W(f \oplus g) = W(f \oplus 0) W(0 \oplus g) = W(0 \oplus g) W(f \oplus 0)$, factorizing algebraic $S$-matrices $S(F_S + F_P) = S(F_S) S(F_P) = S(F_P) S(F_S)$, and causal antisymmetry $\sigma(u, v) = -\sigma(v, u)$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_interacting_qft_measurement_schemes.py` — Pure-stdlib zero-float exact rational & algebraic verifier.
- `lean/InteractingQftMeasurementSchemes.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
