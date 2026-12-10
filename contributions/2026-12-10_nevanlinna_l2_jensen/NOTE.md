# Bounded Jensen Measures on the Infinite Polydisc and Extension of Nevanlinna Functions to l^2 (`arXiv:2612.09249`)

- **Cycle:** `#3036` | **Contrib:** `#24551` | **Sweep:** `#27272`
- **Opportunity ID:** `OPP-2026-12-10-27177`
- **Domain:** `Functional & Complex Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_nevanlinna_l2.py`](./verify_nevanlinna_l2.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cdd8ef46636331faa35219b7bc9a035e9b914a5cfe288c8ea60026f00e19cae3`
- **Lean 4.36.0 Module:** [`NevanlinnaL2Jensen.lean`](./NevanlinnaL2Jensen.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies polydisc Poisson >= Szego kernel inequality (1+|z|)/(1-|z|) >= 1/(1-|z|^2) >= 1, continuous l^2 -> l^4 norm embedding ||zeta||_4^4 <= ||zeta||_2^4 eq:K, and normalized Jensen measure density weights lem:jensen.

- Verified 3 exact-Q suites covering polydisc kernel inequalities, l^2-to-l^{2*nu} norm majorizations, and discrete radial Jensen densities
- Formalized 20 Init-only Lean 4.36.0 theorems including l4_embed_l2_two, poisson_ge_szego_cleared, and subharmonic_mean_le_max (ALL_ZERO_BAD)
