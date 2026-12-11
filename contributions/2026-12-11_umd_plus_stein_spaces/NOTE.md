# UMD spaces, UMD+ spaces, and Bourgain's vector-valued Stein inequality (`arXiv:2612.17125`)

- **Cycle:** `#3598` | **Contrib:** `#27713` | **Sweep:** `#30949`
- **Opportunity ID:** `OPP-2026-12-11-30409`
- **Domain:** `Functional Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_umd_plus_stein_spaces.py`](./verify_umd_plus_stein_spaces.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3a7f60c841ddb67f0bc55d20ddce3096d00878aa6a6412044d149a964c57db63`
- **Lean 4.36.0 Module:** [`UmdPlusSteinSpaces.lean`](./UmdPlusSteinSpaces.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies strict Banach-space separation UMD -> UMD+ -> Stein via dual complex spaces X and X* (thm:main, eq:branch:comparison, lem:scale, lem:dual:stop): tree branch martingale norm sandwich M_n/sqrt(N), dyadic block factor 8*(2*(C+1))^2 = 32*(C+1)^2, and stopping-time jump count R^2*E[J-1] <= N.

- Verified 3 exact-Q Banach-martingale suites confirming branch martingale upper/lower matching, dyadic block gluing identity, and Hilbert martingale difference orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including dyadic_block_gluing_const, norm_comparison_sandwich, and stein_property_submultiplicative (ALL_ZERO_BAD)
