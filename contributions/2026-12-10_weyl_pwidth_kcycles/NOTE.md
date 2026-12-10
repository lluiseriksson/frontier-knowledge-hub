# Weyl law for the p-width of k-cycles (`arXiv:2612.08553`)

- **Cycle:** `#3273` | **Contrib:** `#25858` | **Sweep:** `#28844`
- **Opportunity ID:** `OPP-2026-12-10-28749`
- **Domain:** `Differential Geometry / Geometric Topology (math.DG; math.GT)`
- **Python Verifier (`-W error`):** [`verify_weyl_pwidth_kcycles.py`](./verify_weyl_pwidth_kcycles.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fd4e37d8807a22652f76945783c03d64b6af379d88b4cf226e2fc6dbe41fa679`
- **Lean 4.36.0 Module:** [`WeylPwidthKcycles.lean`](./WeylPwidthKcycles.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Weyl k-cycle scaling exponent complementarity (n-k)/n + k/n = 1 across 1 <= k < n <= 7 (thm:weyl, eq:weyl), cubical detection ambient dimension gap (lem:detect), and simplex volume bracket [64/27, 271/10] (eq:mod-vol).

- Verified 3 exact-Q geometric-measure Weyl suites confirming scaling exponent complementarity, cubical subcomplex ambient margins, and model simplex volume brackets
- Formalized 20 Init-only Lean 4.36.0 theorems including cubical_embedding_dim_strict, weyl_exponent_complement, and cycle_codimension_pos (ALL_ZERO_BAD)
