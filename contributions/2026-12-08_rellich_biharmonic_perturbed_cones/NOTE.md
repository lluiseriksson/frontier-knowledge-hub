# Linear biharmonic Dirichlet problems on perturbed cones involving the Rellich potential (`arXiv:2612.11285`)

- **Cycle:** `#1879` | **Contrib:** `#18390` | **Sweep:** `#19886`
- **Opportunity ID:** `OPP-2026-12-08-19916`
- **Domain:** `Partial Differential Equations & Rellich Inequalities (math.AP)`
- **Python Verifier (`-W error`):** [`verify_rellich_biharmonic_perturbed_cones.py`](./verify_rellich_biharmonic_perturbed_cones.py) — `CHECKS=95`, `OVERALL: ALL PASS`, `CERT_SHA256=a81359e9332d34fe9d5d1a2850e8f510c69cdaf535389e2971de9c19d2ccce4f`
- **Lean 4.36.0 Module:** [`lean/RellichBiharmonicPerturbedCones.lean`](./lean/RellichBiharmonicPerturbedCones.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Rellich cone spectral equivalence mu_0(C) = m_d(omega) with R_d = (d(d-4)/4)^2, punctured-cone collapse at lambda > 0, and biharmonic-Hessian identity.

- Verified exact Q Rellich constants R_d for d=1..12 (R_4=0, R_5=25/16), shifted spherical harmonic symbols >= R_d, discrete Fourier |Delta|^2 == |D^2|^2, and J_lambda monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems for critical dimension d=4 Rellich vanishing, d>=5 positivity, and biharmonic Fourier Hessian equality (ALL_ZERO_BAD)
