# A C*-framework for higher-order bulk-boundary correspondences (arXiv:2406.04226)

- **Authors:** Julio Cesar Polo Ojito, Emil Prodan, Tom Stoiber (`math-ph`, `math.OA`)
- **Pure-stdlib zero-float verifier:** [verify_ojito_prodan_stoiber_higher_order_cstar.py](verify_ojito_prodan_stoiber_higher_order_cstar.py) — `80/80` exact-Q checks pass (`CERT_SHA256=4d553d54dd72ef959771e27f666b3d2495b0c4a65cb0299545e7af7284d9d441`).
  - Verifies exact Benalcazar-Bernevig-Hughes (BBH) $\pi$-flux quadrupole intracell and $L=2$ periodic bulk Hamiltonian gaps ($H_{\mathrm{intra}}^2 = 2I_4$, $H_{\mathrm{bulk},L=2}^2 = 2I_{16}$), chiral grading anticommutation, projective order-$8$ $C_4$ symmetry ($C_4^4 = -I_4$), open-corner zero-mode filtration (`Prop:Filtrations`, `Th:Main`), and transversal strata counts on quarter-plane and square-wire geometries (`Sec:Quarter`, `Sec:Wire`).
- **Lean 4.36.0 kernel:** [OjitoProdanStoiberHigherOrderCstar.lean](lean/OjitoProdanStoiberHigherOrderCstar.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
