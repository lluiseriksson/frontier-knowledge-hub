# Sweep #30361 — Quantum dynamics of repeated Gutzwiller projection (`arXiv:2612.17337`, Cycle #3455)

- **Date:** 2026-12-11
- **Paper:** *Quantum dynamics of repeated Gutzwiller projection*, `arXiv:2612.17337` (`Strongly Correlated Electrons (cond-mat.str-el); Statistical Mechanics (cond-mat.stat-mech); Quantum Physics (quant-ph)`)
- **Contribution:** [#27210 — `contributions/2026-12-11_gutzwiller_floquet_projection/NOTE.md`](../contributions/2026-12-11_gutzwiller_floquet_projection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30266` | **Verifier SHA-256:** `9fb9345b6778ecefbd3d2f3e4dde3cd9dafb3a92948d916ee22c3adde61d87ae`
- **Verification:** **CLEAN PASS** — `python -W error verify_gutzwiller_floquet_projection.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GutzwillerFloquetProjection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gutzwiller-Floquet suites confirming projected-gate = swap decomposition, exponential singlet damping away from J = 0, pi/4, and 4+2=6 projection idempotence
- Formalized 20 Init-only Lean 4.36.0 theorems including projected_gate_identity_coeff_i, triplet_singlet_orthogonal, and singlet_damping_le_one (ALL_ZERO_BAD)
