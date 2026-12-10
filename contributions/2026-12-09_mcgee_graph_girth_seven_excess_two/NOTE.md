# The McGee graph is the unique regular graph of girth seven and excess two (`arXiv:2612.09916`)

- **Cycle:** `#2776` | **Contrib:** `#22796` | **Sweep:** `#25232`
- **Opportunity ID:** `OPP-2026-12-09-25137`
- **Domain:** `Algebraic Graph Theory & Combinatorics, McGee Graph & Moore Bounds (math.CO)`
- **Python Verifier (`-W error`):** [`verify_mcgee_girth_seven.py`](./verify_mcgee_girth_seven.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a47e2e552d58b0988ca05efe558fe88b0dcf3b3713c4dcfa3d954dc51bf2cd59`
- **Lean 4.36.0 Module:** [`lean/McGeeGirthSevenExcess.lean`](./lean/McGeeGirthSevenExcess.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 24-vertex McGee graph (girth=7, M_3=22, 36 edges), Q_3(A) = J - E matching involution (deg(E)=2), and odd-d excess-3 parity obstruction.

- Verified 3 exact combinatorial suites on the 24-vertex McGee LCF graph (girth 7, M_3=22, Q_3(A)=J-E commuting 2-factor matching) and 14 odd-degree handshake bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mooreGirth7_poly_form, odd_deg_excess3_odd, and odd_deg_excess4_even (ALL_ZERO_BAD)
