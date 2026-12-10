# Sweep #26791 — The C^{p'}-regularity conjecture under axial symmetry (`arXiv:2612.09332`, Cycle #3000)

- **Date:** 2026-12-10
- **Paper:** *The C^{p'}-regularity conjecture under axial symmetry*, `arXiv:2612.09332` (`Analysis of PDEs & Degenerate Elliptic Regularity (math.AP)`)
- **Contribution:** [#24145 — `contributions/2026-12-10_cp_regularity_axial/NOTE.md`](../contributions/2026-12-10_cp_regularity_axial/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26696` | **Verifier SHA-256:** `b3a7fa0ed87af6311fb3b29a6974ef35032e72b57432e7efe8bdc702792ce476`
- **Verification:** **CLEAN PASS** — `python -W error verify_cp_regularity_axial.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CpRegularityAxial.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering unit-Pythagorean A_nu ellipticity bounds, Phi_beta(tau) negativity across tau in [0,1], and p-dual conjugate identities
- Formalized 20 Init-only Lean 4.36.0 theorems including ellipticity_upper, barrier_tau0_neg, and barrier_tau1_neg (ALL_ZERO_BAD)
