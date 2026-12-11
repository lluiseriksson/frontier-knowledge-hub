# Local-global properties of the Dilworth number (`arXiv:2612.17244`)

- **Cycle:** `#3531` | **Contrib:** `#27646` | **Sweep:** `#30882`
- **Opportunity ID:** `OPP-2026-12-11-30342`
- **Domain:** `Commutative Algebra (math.AC)`
- **Python Verifier (`-W error`):** [`verify_local_global_dilworth_number.py`](./verify_local_global_dilworth_number.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=867dcf225c7db082b0a91fe4b123c8a3a9b4a6940794e696ec3d8f8982f6425c`
- **Lean 4.36.0 Module:** [`LocalGlobalDilworthNumber.lean`](./LocalGlobalDilworthNumber.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies local-global Dilworth dichotomy mu*(M) = rk_A(M) + 1 vs mu_*(M) = rk_A(M) over nonfactorial Dedekind domains (thm:connected, lem:dimred), short-exact-sequence subadditivity mu*(E) <= mu*(M) + mu*(N) (lem:add), product-ring max formula, and Forster-Swan dim <= 1 bounds.

- Verified 3 exact-Q commutative-algebra suites confirming local-global Dilworth gap = 1, exact sequence subadditivity, and Krull dimension <= 1 bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including nonfactorial_dedekind_projective_gap, product_ring_max_vs_sum, and local_direct_sum_scale (ALL_ZERO_BAD)
