# Sweep #20044 — Building the Maldacena-Ludwig Wall by Condensing Twist Fields (`arXiv:2612.11524`, Cycle #2037)

- **Date:** 2026-12-08
- **Paper:** *Building the Maldacena-Ludwig Wall by Condensing Twist Fields*, `arXiv:2612.11524` (`Conformal Defect Field Theory & Spin Chains (hep-th)`)
- **Contribution:** [#18548 — `contributions/2026-12-08_maldacena_ludwig_twist_condensation/NOTE.md`](../contributions/2026-12-08_maldacena_ludwig_twist_condensation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20074` | **Verifier SHA-256:** `8cce96d246251a2e2b6c05b60200a58374605d002787023551ad1a030da85acd`
- **Verification:** **CLEAN PASS** — `python -W error verify_maldacena_ludwig_twist_condensation.py` -> `CHECKS=27`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MaldacenaLudwigTwistCondensation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 27 exact Gaussian-integer Pauli matrix identities, H_hop/H_Andreev eigenvalues in {-2,0,2}, staggered projectors, and dual bosonization
- Formalized 20 Init-only Lean 4.36.0 theorems including chiral_recover_right, chiral_recover_left, and boson_norm_identity_diag (ALL_ZERO_BAD)
