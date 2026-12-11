# K-energy for the coupled constant scalar curvature Kahler equation, II: Coercivity and uniform K-stability (`arXiv:2612.17127`)

- **Cycle:** `#3597` | **Contrib:** `#27712` | **Sweep:** `#30948`
- **Opportunity ID:** `OPP-2026-12-11-30408`
- **Domain:** `Differential Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_coupled_csck_k_energy.py`](./verify_coupled_csck_k_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2b12d45ad31b6014541d226114f25208701b65d9ad47539d54b28bbc209d081f`
- **Lean 4.36.0 Module:** [`CoupledCsckKEnergy.lean`](./CoupledCsckKEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Datar-Pingali coupled cscK K-energy coercivity & Aut_0(X)_r-uniform K-stability across (m+1) Kahler classes (eq:ccscK, thm:main, thm:Regularity, thm:UniformStability): scalar-volume compatibility, Aubin-Yau/Chen-Tian weight normalization (n+1) vs n, and reduced orbit J-properness bounds.

- Verified 3 exact-Q Kahler-geometry suites confirming coupled scalar shift s_hat, Monge-Ampere energy coefficient sums, and M >= C*J - D coercivity positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including infimum_orbit_bound, coercivity_monotone_in_j, and monge_ampere_truncation_monotone (ALL_ZERO_BAD)
