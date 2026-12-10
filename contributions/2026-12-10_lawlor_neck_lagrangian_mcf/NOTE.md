# Lawlor neck blow-ups for rational Lagrangian mean curvature flow in C^n (`arXiv:2612.09478`)

- **Cycle:** `#2937` | **Contrib:** `#24082` | **Sweep:** `#26728`
- **Opportunity ID:** `OPP-2026-12-10-26633`
- **Domain:** `Differential Geometry & Mean Curvature Flow (math.DG)`
- **Python Verifier (`-W error`):** [`verify_lawlor_neck_mcf.py`](./verify_lawlor_neck_mcf.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=22ac31216aba5f5688865087962244ac95664885ec8f2bf591f097f3894f45db`
- **Lean 4.36.0 Module:** [`LawlorNeckLagrangianMCF.lean`](./LawlorNeckLagrangianMCF.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies calibrated unit-quaternion products q(phi_1,u_1)...q(phi_n,u_n) = (-1)^k eq:product (lem:axes), complex structure J skew-orthogonality <Jv, v> = 0 eq:gradf, and parabolic Huisken rescaling eq:scaling.

- Verified 3 exact-Q suites covering non-abelian & complementary rational unit-quaternion angle sums, J^2 = -I skew-orthogonality, and dimensional parabolic scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including quat_angle_triple_n3_k1_witness, quat_angle_quad_n4_k2_witness, and complex_J_skew_orthogonal (ALL_ZERO_BAD)
