# Two-Element Extension Dichotomy for Conway-Guy Tails and a Machine-Checked Classification for n = 11 (`arXiv:2612.17291`)

- **Cycle:** `#3493` | **Contrib:** `#27248` | **Sweep:** `#30399`
- **Opportunity ID:** `OPP-2026-12-11-30304`
- **Domain:** `Discrete Mathematics (cs.DM); Logic in Computer Science (cs.LO); Combinatorics (math.CO); Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_conway_guy_extension_dichotomy.py`](./verify_conway_guy_extension_dichotomy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=720e42500c028ed3d6eb39299b784cc9b2617544ca385e3e1474c2b24546e544`
- **Lean 4.36.0 Module:** [`ConwayGuyExtensionDichotomy.lean`](./ConwayGuyExtensionDichotomy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Conway-Guy sequence u_0..u_12 (u_11 = 594, 2048 distinct subset sums of S_11), triangular transition step identity 3(a_1(n) - a_0(n)) - a_1(n) = u_{p(n)} - u_{p(n-1)}, universal {2d, 3d} -> {d, 2d} twin swap, and exact 15 non-seed replacements attaining 718 at n = 11.

- Verified 3 exact-Q additive combinatorics suites confirming 2048-subset sum-distinctness of S_11 and F(287), triangular transitions T(s), and 55/165 core bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including step_identity_algebra, swap_pair_sum_preserved, and lunnon_l_r_step_shift (ALL_ZERO_BAD)
