# Sweep #30344 — Size-Ramsey for bounded-degree graphs via containers (`arXiv:2612.15401`, Cycle #3438)

- **Date:** 2026-12-11
- **Paper:** *Size-Ramsey for bounded-degree graphs via containers*, `arXiv:2612.15401` (`Combinatorics (math.CO)`)
- **Contribution:** [#27193 — `contributions/2026-12-11_size_ramsey_bounded_deg_containers/NOTE.md`](../contributions/2026-12-11_size_ramsey_bounded_deg_containers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30249` | **Verifier SHA-256:** `79ff08454d0d9e823f056b62e133be5492e33a7a029dcb9dc55ba2a6f5ddce32`
- **Verification:** **CLEAN PASS** — `python -W error verify_size_ramsey_bounded_deg_containers.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SizeRamseyBoundedDegContainers.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q extremal-combinatorics suites confirming exact (D-2)*(D-3) savings polynomial for D=3..10, m_2 clique density (D+2)/2, and Conlon edge scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including size_ramsey_exponent_diff_factor, size_ramsey_improves_all_delta_ge_four, and clique_m2_density_exact (ALL_ZERO_BAD)
