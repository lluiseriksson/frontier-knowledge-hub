# Sweep #14339 — Read (arXiv:2411.11993): Geometric Fixed Points of Real Topological Cyclic Homology of Z/4 (`arXiv:2411.11993`, Cycle #1227)

- **Date:** 2026-12-06
- **Paper:** *On the geometric fixed points of the real topological cyclic homology of Z/4*, `arXiv:2411.11993` (`math.AT`)
- **Contribution:** [#13396 — `contributions/2026-12-06_read_geometric_fixed_points_tcr_z4/NOTE.md`](../contributions/2026-12-06_read_geometric_fixed_points_tcr_z4/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14369` | **Lemma ID:** `LEM-2026-12-06-333316586`
- **Verification:** **CLEAN PASS** — verify_read_geometric_fixed_points_tcr_z4.py PASS 45/45 + ReadGeometricFixedPointsTCRZ4.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `29c4afba016beebc38b1c057b0cdcec462030ea4f638d9a471c555d5aa41fab3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 45/45 exact checks including exhaustive C_2-invariant counting on (Z/2)^k and (Z/4)^r tensor squares.
Confirmed Theorem thm:intro_thr_groups ranks [1,3,6,10,15,21,28] = T(i+1) and Theorem thm:intro_tcr_groups low-degree group orders.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including triNum_double, triNum_step_identity, and tcr_euler_deg0_balance.
