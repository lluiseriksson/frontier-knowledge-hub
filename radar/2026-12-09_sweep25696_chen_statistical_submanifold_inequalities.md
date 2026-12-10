# Sweep #25696 — Geometric inequalities for statistical submanifolds: A survey (`arXiv:2612.09882`, Cycle #2795)

- **Date:** 2026-12-09
- **Paper:** *Geometric inequalities for statistical submanifolds: A survey*, `arXiv:2612.09882` (`Differential & Information Geometry, Chen Statistical Submanifolds (math.DG)`)
- **Contribution:** [#23185 — `contributions/2026-12-09_chen_statistical_submanifold_inequalities/NOTE.md`](../contributions/2026-12-09_chen_statistical_submanifold_inequalities/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25601` | **Verifier SHA-256:** `92eff17a1a03d740a97b55a7a2a7a25c8095d4a3dd03e82a84bfde4be7129954`
- **Verification:** **CLEAN PASS** — `python -W error verify_chen_statistical_submanifolds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ChenStatSubmanifolds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Chen delta invariants (a=9, b=75/8), Wintgen sum-of-squares gap (139/1296), and Ricci squared gap (169/576)
- Formalized 20 Init-only Lean 4.36.0 theorems including wintgenGap18_double_eq_sos, ricciSplitGap_factor, and wintgenGap18_shift (ALL_ZERO_BAD)
