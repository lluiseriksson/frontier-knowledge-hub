# Sweep #19828 — Locally Uniform-in-Time Control for the Effective Dynamics of Weakly Interacting Bosons in the Iterated High-Density Thermodynamic Limit (`arXiv:2612.11427`, Cycle #1821)

- **Date:** 2026-12-08
- **Paper:** *Locally Uniform-in-Time Control for the Effective Dynamics of Weakly Interacting Bosons in the Iterated High-Density Thermodynamic Limit*, `arXiv:2612.11427` (`Mathematical Physics & Quantum Many-Body Dynamics (math-ph)`)
- **Contribution:** [#18332 — `contributions/2026-12-08_effective_dynamics_bosons_wiener/NOTE.md`](../contributions/2026-12-08_effective_dynamics_bosons_wiener/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19858` | **Verifier SHA-256:** `8a3ca6ff6d8160805183df7bbbcf72ff639b1dc010394f52f8ed21501167d06d`
- **Verification:** **CLEAN PASS** — `python -W error verify_effective_dynamics_bosons_wiener.py` -> `CHECKS=646`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EffectiveDynamicsBosonsWiener.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q discrete Fourier convolution norms ||Phi*Psi||_{A^0} <= ||Phi|| ||Psi|| and ||Phi*Psi||_{A^2} <= (4/3)||Phi|| ||Psi|| plus pointwise weights over [-12,12]^2
- Formalized 20 Init-only Lean 4.36.0 theorems for positive quadratic Sobolev weights, even symmetry w(-k)=w(k), and base-case submultiplicativity (ALL_ZERO_BAD)
