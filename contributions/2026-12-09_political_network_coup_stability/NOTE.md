# Stable Leadership and Coups in Political Networks (`arXiv:2612.10120`)

- **Cycle:** `#2687` | **Contrib:** `#21922` | **Sweep:** `#24253`
- **Opportunity ID:** `OPP-2026-12-09-24158`
- **Domain:** `Theoretical Economics & Social Networks, Coup Stability (econ.TH, physics.soc-ph)`
- **Python Verifier (`-W error`):** [`verify_political_network_coup_stability.py`](./verify_political_network_coup_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=44a1de5db489ff1c50f658974ee4abe54d09f077b231d4f6f65c0875e2be5699`
- **Lean 4.36.0 Module:** [`lean/PoliticalNetworkCoupStability.lean`](./lean/PoliticalNetworkCoupStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies coup-stability margin mu(i) = min_{j != i}(floor(n/2) + 1 - |P(j,i)|), deg >= n/2 sufficiency, and one-link metric contraction.

- Verified 3 exact shortest-path network coup-stability suites (6-node perturbed cycle, 7-node median tree, and exact 1-link distance shortcut)
- Formalized 20 Init-only Lean 4.36.0 theorems including onelink_nonincreasing, coup_stable_iff_mu_pos, and exclusive_neighbor_cap (ALL_ZERO_BAD)
