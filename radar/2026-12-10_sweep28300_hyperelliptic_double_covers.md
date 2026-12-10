# Sweep #28300 — Special Double Coverings of Hyperelliptic Curves (`arXiv:2612.08870`, Cycle #3174)

- **Date:** 2026-12-10
- **Paper:** *Special Double Coverings of Hyperelliptic Curves*, `arXiv:2612.08870` (`Algebraic Geometry (math.AG)`)
- **Contribution:** [#25429 — `contributions/2026-12-10_hyperelliptic_double_covers/NOTE.md`](../contributions/2026-12-10_hyperelliptic_double_covers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28205` | **Verifier SHA-256:** `395667ed537b6c2134b462b5c94defa9416644fea20934af67f0e4b52a62062a`
- **Verification:** **CLEAN PASS** — `python -W error verify_hyperelliptic_double_covers.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HyperellipticDoubleCovers.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact algebraic-curve suites confirming Riemann-Hurwitz Klein-4 genus decomposition, compatible cover counts (10 at g=2, n=1), and group order 72
- Formalized 20 Init-only Lean 4.36.0 theorems including accola_kani_rosen_genus_cleared, genus_cover_positive, and fixed_point_partition_sum (ALL_ZERO_BAD)
