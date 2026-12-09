# A characterization of k-linear Stein--Weiss inequalities (`arXiv:2612.10849`)

- **Cycle:** `#2391` | **Contrib:** `#20517` | **Sweep:** `#22623`
- **Opportunity ID:** `OPP-2026-12-09-22213`
- **Domain:** `k-Linear Stein-Weiss Inequalities & Deficit Characterization (math.CA)`
- **Python Verifier (`-W error`):** [`verify_stein_weiss_deficit_bounds.py`](./verify_stein_weiss_deficit_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4116333e5424d7b29d4a2f359f33551e6a5ac7defdeb1369b1364f8757a29586`
- **Lean 4.36.0 Module:** [`lean/SteinWeissDeficitBounds.lean`](./lean/SteinWeissDeficitBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies k-linear Stein-Weiss subset deficits a(J) = b(J) - D(J) <= b(J), full-set scaling equality, and local/global exponent compatibility.

- Verified 3 exact-Q bilinear/k-linear Stein-Weiss scaling, subset deficit hierarchy, and endpoint compatibility checks
- Formalized 20 Init-only Lean 4.36.0 theorems including deficitA_eq_sub_b, deficitA_le_deficitB, and compat_off_pos (ALL_ZERO_BAD)
