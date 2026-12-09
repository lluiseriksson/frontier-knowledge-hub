# Complex saddles and near-extremal limits of Kerr--Newman--AdS4 black holes (`arXiv:2612.10214`)

- **Cycle:** `#2650` | **Contrib:** `#21885` | **Sweep:** `#24216`
- **Opportunity ID:** `OPP-2026-12-09-24121`
- **Domain:** `High Energy Physics - Theory & General Relativity (hep-th, gr-qc)`
- **Python Verifier (`-W error`):** [`verify_kerr_newman_ads_extremal_limit.py`](./verify_kerr_newman_ads_extremal_limit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b695e612c138529946a89e9249ef3c109ca85751a6817fd8db5f2245883ac363`
- **Lean 4.36.0 Module:** [`lean/KerrNewmanAdsExtremalLimit.lean`](./lean/KerrNewmanAdsExtremalLimit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Kerr-Newman-AdS4 mass-radius relation 2*r_+*m = (r_+^2+a^2)(1+r_+^2)+q^2, horizon Delta_R(r_+)=0, and subextremal J <= E bound.

- Verified 3 exact-Q KN-AdS4 ADM mass-charge-spin identity, Delta_R(r_+) = 0 horizon root, and Schwarzschild-AdS4 lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mass_num_pos, horizon_delta_zero_iff, and subextremal_spin_strict_drop (ALL_ZERO_BAD)
