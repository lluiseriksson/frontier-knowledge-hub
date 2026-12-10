# Nonintegral Critical Exponents of Graphs: Five Vertices, Theta Graphs, and Triangle-Free Counterexamples (`arXiv:2612.09089`)

- **Cycle:** `#3077` | **Contrib:** `#24967` | **Sweep:** `#27758`
- **Opportunity ID:** `OPP-2026-12-10-27663`
- **Domain:** `Combinatorics & Classical Analysis (math.CO; math.CA)`
- **Python Verifier (`-W error`):** [`verify_graph_critical_exp.py`](./verify_graph_critical_exp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5946b01816d280c17afc1f3736d0a15ea19e4a6384ddbcd9a7083cbe7336add5`
- **Lean 4.36.0 Module:** [`GraphCriticalExponents.lean`](./GraphCriticalExponents.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies chordal critical exponent CE(G) = r(G) - 2 and sandwich r(G) - 2 <= CE(G) <= tw(G) eq:sandwich, Hadamard power PSD preservation for p = 1..5 thm:known, and Schur product closure.

- Verified 3 exact-Q Hadamard-power and minor-determinant PSD suites confirming K_2..K_5 chordal bounds, 3x3 Toeplitz entrywise powers, and 2x2 Schur product positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including schur_product_2x2_psd, chordal_sandwich_bounds, and norm_domination_square (ALL_ZERO_BAD)
