# Non-Abelian Hypercohomology with Coefficients in a Crossed Module and Galois Cohomology (arXiv:2606.07768)

- **Author:** Mikhail Borovoi (`math.NT`, `math.GR`)
- **Pure-stdlib zero-float verifier:** [verify_borovoi_crossed_module_hypercohomology.py](verify_borovoi_crossed_module_hypercohomology.py) — `1091/1091` exact checks pass (`CERT_SHA256=f1c261c0e2ee64c3aa008377a7fef175e86c0ce5dfba50a9ab02995c0a78e31e`).
  - Exhaustively verifies Peiffer identity (2.1.1), equivariance (2.1.2), and Lemma 2.4 (`ker alpha` central & $G$-invariant, `im alpha` normal) on the central extension crossed module $D_4 \twoheadrightarrow V_4$ and inner automorphism crossed module $S_3 \to \mathrm{Aut}(S_3)$.
  - Verifies Section 2.6 twisted group structure on $C^0, Z^0$, homomorphism $\nu: F \to Z^0$, Example 1.4(4) $|\mathbf{H}^0(D_4 \to V_4)| = |H^1(C_2, C_2)| = 2$, full Dedecker Section 2.7 1-cocycle orbit enumeration $|\mathbf{H}^1(D_4 \to V_4)| = |H^2(C_2, C_2)| = 2$ (Example 2.9(4)), and injective $C_2 \hookrightarrow C_4$ orbit count $|\mathbf{H}^1(C_2 \to C_4)| = |H^1(C_2, C_2)| = 2$ (Example 2.9(3)).
- **Lean 4.36.0 kernel:** [BorovoiCrossedModuleHypercohomology.lean](lean/BorovoiCrossedModuleHypercohomology.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, including general `Grp`/`CrossedMod` proofs of Lemma 2.4(i)-(iii), zero `sorry`, zero warnings).
