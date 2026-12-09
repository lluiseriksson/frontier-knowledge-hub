# A Portable C++17 Framework for Evaluating Scalarized GAMS Mixed Complementarity Problems (`arXiv:2612.10059`)

- **Cycle:** `#2713` | **Contrib:** `#22318` | **Sweep:** `#24724`
- **Opportunity ID:** `OPP-2026-12-09-24629`
- **Domain:** `Optimization & Control / Mathematical Software, Mixed Complementarity Problems (math.OC, cs.MS)`
- **Python Verifier (`-W error`):** [`verify_scalarized_gams_mcp.py`](./verify_scalarized_gams_mcp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b8294fd2cdeeb870c2803387434713d06a269f6197b636a95ef951dd476fe687`
- **Lean 4.36.0 Module:** [`lean/ScalarizedGamsMcpComplementarity.lean`](./lean/ScalarizedGamsMcpComplementarity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies box-constrained MCP-to-VI equivalence, NCP min(x,F) = 0 and Fischer-Burmeister norm equivalence, and box-clamp projection bounds.

- Verified 3 exact-Q suites covering 12 MCP/VI/projection cases, 16 NCP/min/FB equivalences, and 9 GAMS LHS-RHS + power(0,N) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mcp_implies_vi, ncp_implies_min_zero, and fb_eq_implies_product_zero (ALL_ZERO_BAD)
