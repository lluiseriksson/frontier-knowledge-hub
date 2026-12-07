# Factorizations, Classifying Complements, and Deformation Maps for Lie-Yamaguti Algebras (arXiv:2605.25576)

- **Author:** Apurba Das (`math.RA`, MSC `17A30, 17A36, 17A40, 17B40`)
- **Pure-stdlib zero-float verifier:** [verify_das_lie_yamaguti_deformation_maps.py](verify_das_lie_yamaguti_deformation_maps.py) — `1291/1291` exact checks pass (`CERT_SHA256=342e39074782eefa817917b8ebc2084a4d5eee774eb57ee3bba7f5fb0c44d0c7`).
  - Verifies all four defining Lie-Yamaguti algebra identities and five representation axioms across 2D affine LYA (`eq. lie-ly`), 3D non-Lie left Leibniz LYA (`eq. leib-ly`), Lie triple systems, and adjoint representations.
  - Verifies relative Rota-Baxter operators $R$ of weight $0$ (`defor-1`, `defor-2`), Theorem `thm-induced`(i) induced Lie-Yamaguti algebra $\mathfrak{h}_r$, and Theorem `thm-induced`(ii) induced representation $(\mathfrak{g}; \psi_r, \nu_r)$, plus 1-cochain cocycle vanishing $\delta(d)=0$ for inner derivations.
- **Lean 4.36.0 kernel:** [DasLieYamagutiDeformationMaps.lean](lean/DasLieYamagutiDeformationMaps.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
