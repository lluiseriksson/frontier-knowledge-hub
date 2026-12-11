# Nonvarying and varying strata of Abelian differentials (`arXiv:2612.17279`)

- **Cycle:** `#3502` | **Contrib:** `#27257` | **Sweep:** `#30408`
- **Opportunity ID:** `OPP-2026-12-11-30313`
- **Domain:** `Algebraic Geometry (math.AG); Geometric Topology (math.GT)`
- **Python Verifier (`-W error`):** [`verify_varying_strata_abelian_differentials.py`](./verify_varying_strata_abelian_differentials.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b452fb2041f2e8131634526fbc0915e0de950c9ec8623a442ef4d9e83ddc7f87`
- **Lean 4.36.0 Module:** [`VaryingStrataAbelianDifferentials.lean`](./VaryingStrataAbelianDifferentials.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies strata classification bounds (g >= 6 nonhyperelliptic varying thm:main, g >= 5 non-tautological H_g(2g-4,1,1) cor:hyp-arbitrary, H(6,1,1) & H(9,1)), minimal-degree CMSZ asymptotics < 1/2, hook character polynomial identity (eq:hook-character), and harmonic weights w_r.

- Verified 3 exact-Q algebraic-geometry suites confirming Gauss-Bonnet zero orders, hook character polynomials (eq:hook-character) & palindromic w_r, and 3-variations bound
- Formalized 20 Init-only Lean 4.36.0 theorems including minimal_hyp_stratum_zero_sum, cmsz_asymptotic_below_half, and hook_degree_total (ALL_ZERO_BAD)
