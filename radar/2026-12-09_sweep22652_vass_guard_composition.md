# Sweep #22652 — Reachability in Binary 3-VASS: Singly Exponential Witnesses and PSPACE-Completeness (`arXiv:2612.10793`, Cycle #2420)

- **Date:** 2026-12-09
- **Paper:** *Reachability in Binary 3-VASS: Singly Exponential Witnesses and PSPACE-Completeness*, `arXiv:2612.10793` (`Binary 3-VASS Reachability & Guard Composition (cs.FL, cs.LO)`)
- **Contribution:** [#20546 — `contributions/2026-12-09_vass_guard_composition/NOTE.md`](../contributions/2026-12-09_vass_guard_composition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22242` | **Verifier SHA-256:** `c2ba24b3ebc7e4513b2cfa64ca56633086d0b6f58f333472935490c3b8bcdc1e`
- **Verification:** **CLEAN PASS** — `python -W error verify_vass_guard_composition.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VassGuardComposition.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact 3-VASS path guard composition, cone piece L1 norm bound, and unary witness size checks
- Formalized 20 Init-only Lean 4.36.0 theorems including compGuard_enables_second, compGuard_zero_second, and unarySize_ge_base_edges (ALL_ZERO_BAD)
