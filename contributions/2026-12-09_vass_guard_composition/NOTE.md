# Reachability in Binary 3-VASS: Singly Exponential Witnesses and PSPACE-Completeness (`arXiv:2612.10793`)

- **Cycle:** `#2420` | **Contrib:** `#20546` | **Sweep:** `#22652`
- **Opportunity ID:** `OPP-2026-12-09-22242`
- **Domain:** `Binary 3-VASS Reachability & Guard Composition (cs.FL, cs.LO)`
- **Python Verifier (`-W error`):** [`verify_vass_guard_composition.py`](./verify_vass_guard_composition.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c2ba24b3ebc7e4513b2cfa64ca56633086d0b6f58f333472935490c3b8bcdc1e`
- **Lean 4.36.0 Module:** [`lean/VassGuardComposition.lean`](./lean/VassGuardComposition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3-VASS sequential path guard composition max(g1, g2 - eff1), nonnegativity invariants, and unary witness size bounds.

- Verified 3 exact 3-VASS path guard composition, cone piece L1 norm bound, and unary witness size checks
- Formalized 20 Init-only Lean 4.36.0 theorems including compGuard_enables_second, compGuard_zero_second, and unarySize_ge_base_edges (ALL_ZERO_BAD)
