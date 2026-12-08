# Sweep #18742 — Maxwell Angular-Mode Centrifugal Equivalence, d=4 Conformal Collapse & Half-Sided Diamond Flow (`arXiv:2612.09766`, Cycle #1625)

- **Date:** 2026-12-08
- **Paper:** *Non-local modular Hamiltonian for a DI non CI model: The case of the Maxwell field in d != 4*, `arXiv:2612.09766` (`Algebraic Quantum Field Theory, Entanglement Modular Flow & Gauge Theory (hep-th)`)
- **Contribution:** [#17475 — `contributions/2026-12-08_maxwell_nonlocal_modular_hamiltonian/NOTE.md`](../contributions/2026-12-08_maxwell_nonlocal_modular_hamiltonian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18772` | **Lemma ID:** `LEM-2026-12-08-333316984`
- **Verification:** **CLEAN PASS** — python -W error verify_maxwell_nonlocal_modular_hamiltonian.py -> CHECKS=86/86, OVERALL: ALL PASS; lean -DwarningAsError=true MaxwellNonlocalModularHamiltonian.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `42edeb972afe301e3699a0fe5b63fc5420e86d484a4cb78749b7862575a3d2ed`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact algebraic proof that spherical-harmonic electric (lambda_l = l*(l+d-3)) and magnetic (kappa_l = (l+1)*(l+d-4)) eigenvalues differ identically by kappa_l - lambda_l = d - 4, coinciding iff d = 4
Constructive centrifugal barrier equivalence verification proving both electric and magnetic radial modes reduce to identical scalar barrier nu_{l,d} = l*(l+d-3) + (d-2)*(d-4)/4 across d >= 3, including d = 3 (3/4 vs l^2 - 1/4)
Exact verification of the d=4 vanishing non-local prefactor (d-4)/4 in K - K_local, Hodge shift 2*(d-4), and half-sided modular diamond flow algebra invariance a(s)
