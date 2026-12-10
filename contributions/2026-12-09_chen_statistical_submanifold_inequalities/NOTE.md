# Geometric inequalities for statistical submanifolds: A survey (`arXiv:2612.09882`)

- **Cycle:** `#2795` | **Contrib:** `#23185` | **Sweep:** `#25696`
- **Opportunity ID:** `OPP-2026-12-09-25601`
- **Domain:** `Differential & Information Geometry, Chen Statistical Submanifolds (math.DG)`
- **Python Verifier (`-W error`):** [`verify_chen_statistical_submanifolds.py`](./verify_chen_statistical_submanifolds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=92eff17a1a03d740a97b55a7a2a7a25c8095d4a3dd03e82a84bfde4be7129954`
- **Lean 4.36.0 Module:** [`lean/ChenStatSubmanifolds.lean`](./lean/ChenStatSubmanifolds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Chen delta invariants a=9, b=75/8, 3D Wintgen scalar gap (139/1296, 0 at umbilic), and Ricci shape inequality (gap=169/576).

- Verified 3 exact-Q suites covering Chen delta invariants (a=9, b=75/8), Wintgen sum-of-squares gap (139/1296), and Ricci squared gap (169/576)
- Formalized 20 Init-only Lean 4.36.0 theorems including wintgenGap18_double_eq_sos, ricciSplitGap_factor, and wintgenGap18_shift (ALL_ZERO_BAD)
