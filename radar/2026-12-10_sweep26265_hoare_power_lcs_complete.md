# Sweep #26265 — Extended Hoare Power Spaces of LCS-Complete and Domain-Complete Spaces (`arXiv:2612.09535`, Cycle #2919)

- **Date:** 2026-12-10
- **Paper:** *Extended Hoare Power Spaces of LCS-Complete and Domain-Complete Spaces*, `arXiv:2612.09535` (`Domain Theory & General Topology (math.GN)`)
- **Contribution:** [#23684 — `contributions/2026-12-10_hoare_power_lcs_complete/NOTE.md`](../contributions/2026-12-10_hoare_power_lcs_complete/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26170` | **Verifier SHA-256:** `05249b46c99bcca60fa319f2dc5dd03ff1315999e57081313edddc655a6f6f5f`
- **Verification:** **CLEAN PASS** — `python -W error verify_hoare_lcs_complete.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HoarePowerLCSComplete.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 finite-topology / dcpo poset suites covering Hoare lower-set completions, closure operator idempotence, and Scott retraction preservation
- Formalized 20 Init-only Lean 4.36.0 theorems including idempotent_retract_fix_iff, closure_idempotent_on_closed, and monotone_order_embedding (ALL_ZERO_BAD)
