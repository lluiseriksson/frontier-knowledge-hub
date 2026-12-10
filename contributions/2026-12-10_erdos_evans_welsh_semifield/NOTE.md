# A solution to the Erdos-Evans-Welsh problem (`arXiv:2612.09330`)

- **Cycle:** `#3002` | **Contrib:** `#24147` | **Sweep:** `#26793`
- **Opportunity ID:** `OPP-2026-12-10-26698`
- **Domain:** `Combinatorics, Logic & Finite Semifields (math.CO; math.LO; math.RA)`
- **Python Verifier (`-W error`):** [`verify_erdos_evans_welsh.py`](./verify_erdos_evans_welsh.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=346444f7ff9934893f321334510f048bd51ddd64521f71bd1bd82e7eb92c25e3`
- **Lean 4.36.0 Module:** [`ErdosEvansWelshSemifield.lean`](./ErdosEvansWelshSemifield.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies characteristic-2 Frobenius square additivity eq:Trwpq, Kantor-Williams presemifield distributivity and zero-divisor freeness over GF(4) eq:KW / lem:KW, and affine plane line/embedding order bounds cor:orderbound.

- Verified 3 finite-algebra suites covering GF(4) Frobenius/trace linearity, full Kantor-Williams presemifield table checks, and partial plane order tower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including gf4_frobenius_three, kwStar_left_distrib, and kwStar_no_zero_divisors (ALL_ZERO_BAD)
