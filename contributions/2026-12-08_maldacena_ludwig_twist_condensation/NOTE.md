# Building the Maldacena-Ludwig Wall by Condensing Twist Fields (`arXiv:2612.11524`)

- **Cycle:** `#2037` | **Contrib:** `#18548` | **Sweep:** `#20044`
- **Opportunity ID:** `OPP-2026-12-08-20074`
- **Domain:** `Conformal Defect Field Theory & Spin Chains (hep-th)`
- **Python Verifier (`-W error`):** [`verify_maldacena_ludwig_twist_condensation.py`](./verify_maldacena_ludwig_twist_condensation.py) — `CHECKS=27`, `OVERALL: ALL PASS`, `CERT_SHA256=8cce96d246251a2e2b6c05b60200a58374605d002787023551ad1a030da85acd`
- **Lean 4.36.0 Module:** [`lean/MaldacenaLudwigTwistCondensation.lean`](./lean/MaldacenaLudwigTwistCondensation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies chiral-dual bosonization invertibility (phi_R, phi_L <-> varphi, theta), Jordan-Wigner [XX, YY]=0 commutation, and XY/Andreev cubic relations H^3 = 4H.

- Verified 27 exact Gaussian-integer Pauli matrix identities, H_hop/H_Andreev eigenvalues in {-2,0,2}, staggered projectors, and dual bosonization
- Formalized 20 Init-only Lean 4.36.0 theorems including chiral_recover_right, chiral_recover_left, and boson_norm_identity_diag (ALL_ZERO_BAD)
