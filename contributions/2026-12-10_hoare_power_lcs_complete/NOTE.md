# Extended Hoare Power Spaces of LCS-Complete and Domain-Complete Spaces (`arXiv:2612.09535`)

- **Cycle:** `#2919` | **Contrib:** `#23684` | **Sweep:** `#26265`
- **Opportunity ID:** `OPP-2026-12-10-26170`
- **Domain:** `Domain Theory & General Topology (math.GN)`
- **Python Verifier (`-W error`):** [`verify_hoare_lcs_complete.py`](./verify_hoare_lcs_complete.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=05249b46c99bcca60fa319f2dc5dd03ff1315999e57081313edddc655a6f6f5f`
- **Lean 4.36.0 Module:** [`HoarePowerLCSComplete.lean`](./HoarePowerLCSComplete.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies finite-poset extended Hoare power spaces C(Y), closure embeddings j_E, Baire G_delta images, and idempotent Scott-continuous retractions.

- Verified 3 finite-topology / dcpo poset suites covering Hoare lower-set completions, closure operator idempotence, and Scott retraction preservation
- Formalized 20 Init-only Lean 4.36.0 theorems including idempotent_retract_fix_iff, closure_idempotent_on_closed, and monotone_order_embedding (ALL_ZERO_BAD)
