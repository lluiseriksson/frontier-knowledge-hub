# Harvest-Now, Forge-Later: Classical Trust Ends at Removal, Not Adoption (`arXiv:2612.11354`)

- **Cycle:** `#1859` | **Contrib:** `#18370` | **Sweep:** `#19866`
- **Opportunity ID:** `OPP-2026-12-08-19896`
- **Domain:** `Cryptography & Post-Quantum Migration Security (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_harvest_now_forge_later_trust.py`](./verify_harvest_now_forge_later_trust.py) — `CHECKS=440`, `OVERALL: ALL PASS`, `CERT_SHA256=b3301fd49dd393ace8ef67e35d02f83afff3ba8e2d6a0f1f2b31817dc15625dd`
- **Lean 4.36.0 Module:** [`lean/HarvestNowForgeLaterTrust.lean`](./lean/HarvestNowForgeLaterTrust.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes exact HNFL exposure windows W_a(Z) = 1[tau_a < 1] max(0, X_{eff,a} - Z) via min(X_a, Y_a) horizon equivalence and [W_a^-, W_a^+] interval bands.

- Verified exhaustive exact Q grid iff conditions across u_a in {0, 1}, CRQC arrival Z antitonicity, and definitely-exposed / uncertain / clear classification intervals
- Formalized 20 Init-only Lean 4.36.0 theorems for updatable vs non-updatable horizon dominance, CRQC antitonicity, and exposure interval monotonicity (ALL_ZERO_BAD)
