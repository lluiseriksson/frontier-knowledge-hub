# Sweep #24724 — A Portable C++17 Framework for Evaluating Scalarized GAMS Mixed Complementarity Problems (`arXiv:2612.10059`, Cycle #2713)

- **Date:** 2026-12-09
- **Paper:** *A Portable C++17 Framework for Evaluating Scalarized GAMS Mixed Complementarity Problems*, `arXiv:2612.10059` (`Optimization & Control / Mathematical Software, Mixed Complementarity Problems (math.OC, cs.MS)`)
- **Contribution:** [#22318 — `contributions/2026-12-09_scalarized_gams_mcp_complementarity/NOTE.md`](../contributions/2026-12-09_scalarized_gams_mcp_complementarity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24629` | **Verifier SHA-256:** `b8294fd2cdeeb870c2803387434713d06a269f6197b636a95ef951dd476fe687`
- **Verification:** **CLEAN PASS** — `python -W error verify_scalarized_gams_mcp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ScalarizedGamsMcpComplementarity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 12 MCP/VI/projection cases, 16 NCP/min/FB equivalences, and 9 GAMS LHS-RHS + power(0,N) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mcp_implies_vi, ncp_implies_min_zero, and fb_eq_implies_product_zero (ALL_ZERO_BAD)
