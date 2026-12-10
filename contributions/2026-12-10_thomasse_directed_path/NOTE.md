# An elementary proof of Thomasse's directed path conjecture (`arXiv:2612.09406`)

- **Cycle:** `#2969` | **Contrib:** `#24114` | **Sweep:** `#26760`
- **Opportunity ID:** `OPP-2026-12-10-26665`
- **Domain:** `Extremal Combinatorics & Directed Graphs (math.CO)`
- **Python Verifier (`-W error`):** [`verify_thomasse_directed_path.py`](./verify_thomasse_directed_path.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7e97ab388264ff303805fa1b1e13f069eab1750b8cf144a15b5e751c247864ad`
- **Lean 4.36.0 Module:** [`ThomasseDirectedPath.lean`](./ThomasseDirectedPath.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Thomassé directed-path spare budget u + a + f > 2d eq:spares, return-endpoint bound |Y| >= d - a + 2 eq:sizes, shifted-set inclusion-exclusion 2|X| = |X U (X-1)| + |X cap (X-1)| eq:shift, and regular-tournament 2d sharpness thm:main.

- Verified 3 exact integer suites covering shifted-set inclusion-exclusion, spare accounting bounds across (d,a,b,f), and regular tournament sharpness
- Formalized 20 Init-only Lean 4.36.0 theorems including spares_sum_exceeds_2d, indicator_incl_excl_step, and endpoint_size_y_monotone (ALL_ZERO_BAD)
