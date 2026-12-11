# Does quantum wave-particle duality relation warrant nonclassicality? (`arXiv:2612.17136`)

- **Cycle:** `#3591` | **Contrib:** `#27706` | **Sweep:** `#30942`
- **Opportunity ID:** `OPP-2026-12-11-30402`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_wave_particle_nonclassicality.py`](./verify_wave_particle_nonclassicality.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=675c831ebc97aea7f995442ef2cafe534862e7117d6d4864fce407720e783094`
- **Lean 4.36.0 Module:** [`WaveParticleNonclassicality.lean`](./WaveParticleNonclassicality.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quantum wave-particle duality nonclassicality certification vs preparation noncontextuality (eq:V, eq:D, eq:qudratic reln, eq:eqn2): exact D^2 + V^2 = 1 saturation, AM-GM path balance 1 - 4q(1-q) = (2q - 1)^2, and strict PNC violation gap (1 - c) - (1 - c)^2 = c*(1 - c) > 0.

- Verified 3 exact-Q quantum-foundations suites confirming exact D^2 + V^2 = 1 complementarity, p^MED >= 1/2 bounds, and strict noncontextual PNC separation
- Formalized 20 Init-only Lean 4.36.0 theorems including balanced_pnc_violation_gap, am_gm_path_product_le_quarter, and quadratic_duality_conservation (ALL_ZERO_BAD)
