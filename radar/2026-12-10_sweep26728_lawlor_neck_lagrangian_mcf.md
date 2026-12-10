# Sweep #26728 — Lawlor neck blow-ups for rational Lagrangian mean curvature flow in C^n (`arXiv:2612.09478`, Cycle #2937)

- **Date:** 2026-12-10
- **Paper:** *Lawlor neck blow-ups for rational Lagrangian mean curvature flow in C^n*, `arXiv:2612.09478` (`Differential Geometry & Mean Curvature Flow (math.DG)`)
- **Contribution:** [#24082 — `contributions/2026-12-10_lawlor_neck_lagrangian_mcf/NOTE.md`](../contributions/2026-12-10_lawlor_neck_lagrangian_mcf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26633` | **Verifier SHA-256:** `22ac31216aba5f5688865087962244ac95664885ec8f2bf591f097f3894f45db`
- **Verification:** **CLEAN PASS** — `python -W error verify_lawlor_neck_mcf.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LawlorNeckLagrangianMCF.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering non-abelian & complementary rational unit-quaternion angle sums, J^2 = -I skew-orthogonality, and dimensional parabolic scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including quat_angle_triple_n3_k1_witness, quat_angle_quad_n4_k2_witness, and complex_J_skew_orthogonal (ALL_ZERO_BAD)
