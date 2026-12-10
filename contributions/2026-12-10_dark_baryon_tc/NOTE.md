# Can Dark Baryons Explain Subthreshold 99mTc Production? (`arXiv:2612.09063`)

- **Cycle:** `#3090` | **Contrib:** `#24980` | **Sweep:** `#27771`
- **Opportunity ID:** `OPP-2026-12-10-27676`
- **Domain:** `High Energy Physics Phenomenology (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_dark_baryon_tc.py`](./verify_dark_baryon_tc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e4924da42e72f99b22b633281749680bc7ad28a4c64be433bae0ff87983efa2c`
- **Lean 4.36.0 Module:** [`DarkBaryonTcThreshold.lean`](./DarkBaryonTcThreshold.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact subthreshold threshold expansion T_th(Delta) eq:thr, Mandelstam invariant match s = (M_R + 2m_n - Delta)^2, and dim-6 coupling scale G_chi = c_chi / Lambda^2 eq:lag.

- Verified 3 exact-Q nuclear-kinematic suites confirming subthreshold energy shift monotonicity for Delta > 0, Mandelstam s threshold identity, and D vs 2*chi mass deficits
- Formalized 20 Init-only Lean 4.36.0 theorems including threshold_quadratic_expansion, mandelstam_threshold_match, and subthreshold_deficit_lowers_energy (ALL_ZERO_BAD)
