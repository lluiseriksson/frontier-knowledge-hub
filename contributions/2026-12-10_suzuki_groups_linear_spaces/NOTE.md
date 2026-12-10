# Line-transitive linear spaces and Suzuki groups Sz(q) (`arXiv:2612.09410`)

- **Cycle:** `#2966` | **Contrib:** `#24111` | **Sweep:** `#26757`
- **Opportunity ID:** `OPP-2026-12-10-26662`
- **Domain:** `Group Theory & Finite Geometry (math.GR)`
- **Python Verifier (`-W error`):** [`verify_suzuki_linear_spaces.py`](./verify_suzuki_linear_spaces.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=be8446de02ae2590d368b4397a0045f7d1dc1a4519566dc67aebebc5da67f55e`
- **Lean 4.36.0 Module:** [`SuzukiGroupsLinearSpaces.lean`](./SuzukiGroupsLinearSpaces.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linear-space incidence equations and Fisher bound r >= k from b >= v eq:2.2, Suzuki cyclic Hall factorization (q - 2s + 1)(q + 2s + 1) = q^2 + 1 for q = 2s^2, and subfield involution bounds q_0^2 - q_0 + 1 < q_0^2.

- Verified 3 exact-Z/Q suites covering Fano/AG(2,3)/PG(2,4) incidence systems, Sz(8)/Sz(32) cyclotomic factorizations, and subfield involution estimates
- Formalized 20 Init-only Lean 4.36.0 theorems including linear_space_fisher_r_ge_k, suzuki_torus_factorization, and subfield_bound_q0 (ALL_ZERO_BAD)
