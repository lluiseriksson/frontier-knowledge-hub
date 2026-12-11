# Size-Ramsey for bounded-degree graphs via containers (`arXiv:2612.15401`)

- **Cycle:** `#3438` | **Contrib:** `#27193` | **Sweep:** `#30344`
- **Opportunity ID:** `OPP-2026-12-11-30249`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_size_ramsey_bounded_deg_containers.py`](./verify_size_ramsey_bounded_deg_containers.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=79ff08454d0d9e823f056b62e133be5492e33a7a029dcb9dc55ba2a6f5ddce32`
- **Lean 4.36.0 Module:** [`SizeRamseyBoundedDegContainers.lean`](./SizeRamseyBoundedDegContainers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact size-Ramsey exponent improvement (2*(D-1)/(D^2+D-4)) - 1/(D-1) = (D-2)*(D-3)/((D-1)*(D^2+D-4)) > 0 for all Delta >= 4 (recovering 3/2 at D=3, eq:sizeRamseyBound), 2-density m_2(K_{D+1}) = (D+2)/2 resolving Conlon's threshold (eq:m2Density), and subquadratic host scaling.

- Verified 3 exact-Q extremal-combinatorics suites confirming exact (D-2)*(D-3) savings polynomial for D=3..10, m_2 clique density (D+2)/2, and Conlon edge scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including size_ramsey_exponent_diff_factor, size_ramsey_improves_all_delta_ge_four, and clique_m2_density_exact (ALL_ZERO_BAD)
