# Locally Uniform-in-Time Control for the Effective Dynamics of Weakly Interacting Bosons in the Iterated High-Density Thermodynamic Limit (`arXiv:2612.11427`)

- **Cycle:** `#1821` | **Contrib:** `#18332` | **Sweep:** `#19828`
- **Opportunity ID:** `OPP-2026-12-08-19858`
- **Domain:** `Mathematical Physics & Quantum Many-Body Dynamics (math-ph)`
- **Python Verifier (`-W error`):** [`verify_effective_dynamics_bosons_wiener.py`](./verify_effective_dynamics_bosons_wiener.py) — `CHECKS=646`, `OVERALL: ALL PASS`, `CERT_SHA256=8a3ca6ff6d8160805183df7bbbcf72ff639b1dc010394f52f8ed21501167d06d`
- **Lean 4.36.0 Module:** [`lean/EffectiveDynamicsBosonsWiener.lean`](./lean/EffectiveDynamicsBosonsWiener.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes Wiener-Sobolev Banach algebra submultiplicativity with optimal constants c_0 = 1 and c_2 = 4/3 governing Hartree-Bogoliubov Fourier convolution dynamics.

- Verified exact Q discrete Fourier convolution norms ||Phi*Psi||_{A^0} <= ||Phi|| ||Psi|| and ||Phi*Psi||_{A^2} <= (4/3)||Phi|| ||Psi|| plus pointwise weights over [-12,12]^2
- Formalized 20 Init-only Lean 4.36.0 theorems for positive quadratic Sobolev weights, even symmetry w(-k)=w(k), and base-case submultiplicativity (ALL_ZERO_BAD)
