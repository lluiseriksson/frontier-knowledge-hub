# Componentwise localization of periodic solutions for first order differential systems (`arXiv:2612.08733`)

- **Cycle:** `#3222` | **Contrib:** `#25477` | **Sweep:** `#28348`
- **Opportunity ID:** `OPP-2026-12-10-28253`
- **Domain:** `Classical Analysis and ODEs (math.CA)`
- **Python Verifier (`-W error`):** [`verify_periodic_component_localization.py`](./verify_periodic_component_localization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=89c8b6dff6a6bd93ab5067c1f23d72c92d1e3ac9a2dc5451dc5ba7428598edba`
- **Lean 4.36.0 Module:** [`PeriodicComponentLocalization.lean`](./PeriodicComponentLocalization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies annular cone shell coercivity c_phi|w| <= phi(w) <= R teorema_index, Harnack Green-kernel lower bound u(t) >= (1/5)||u||_inf lema proprietati, and 2D vector Jensen inequality jensen2.

- Verified 3 exact-Q periodic ODE suites confirming annular shell bounds, positive Harnack constant c=1/5, and 2D vector Jensen margin 8 <= 32/3
- Formalized 20 Init-only Lean 4.36.0 theorems including vector_jensen_two_term, cone_coercivity_chain, and harnack_cone_lower_bound (ALL_ZERO_BAD)
