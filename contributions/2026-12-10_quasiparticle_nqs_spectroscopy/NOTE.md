# Large scale spectroscopy of quantum matter with quasiparticle neural quantum states (`arXiv:2612.08449`)

- **Cycle:** `#3307` | **Contrib:** `#25892` | **Sweep:** `#28878`
- **Opportunity ID:** `OPP-2026-12-10-28783`
- **Domain:** `Strongly Correlated Electrons / Quantum Physics (cond-mat.str-el; quant-ph)`
- **Python Verifier (`-W error`):** [`verify_quasiparticle_nqs_spectroscopy.py`](./verify_quasiparticle_nqs_spectroscopy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0590b19d9d2380e492d8d0f935ac7299feb9dd87bd49e56f1d8428be30f6268d`
- **Lean 4.36.0 Module:** [`QuasiparticleNqsSpectroscopy.lean`](./QuasiparticleNqsSpectroscopy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2x2 generalized eigenvalue Rayleigh quotient bounds E_ground = 2 <= E_mix <= 4 = E_excited (eq:gevp), mean-field + tangent overlap Gram diagonal N_II = 185/144 > 0 (eq:A, eq:tangent-local), and 4-site quasiparticle wavevector inversion k in {0, pi} (eq:qp).

- Verified 3 exact-Q many-body quantum suites confirming GEVP Rayleigh-Ritz variational bracketing, positive Gram overlap 185/144, and Bloch Fourier amplitudes
- Formalized 20 Init-only Lean 4.36.0 theorems including gram_norm_nonneg, rayleigh_variational_lower, and variational_bounds_squeeze (ALL_ZERO_BAD)
