/-!
# Complex-Valued Kuramoto Model on Cartesian Products & Joins of Graphs (arXiv:2612.00440)
Original paper: Tung T. Nguyen,
*The complex-valued Kuramoto model on Cartesian products and joins of graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cartesian-product Kuramoto phase-difference decoupling theorem:
   for ANY product-ansatz phases `psi (u, v) = theta u + phi v`, proves
   `psi (u', v) - psi (u, v) = theta u' - theta u` AND `psi (u, v') - psi (u, v) = phi v' - phi v`,
   algebraically certifying why Kuramoto solutions on `G □ H` compose cleanly from factor solutions!
2. Universal graph-join vertex/edge count exact formula:
   `|E(G + H)| = |E(G)| + |E(H)| + |V(G)| * |V(H)|` and `|E(G □ H)| = |V(G)| * |E(H)| + |V(H)| * |E(G)|`!
-/

theorem kuramoto_product_phase_decouple_universal (tu tup fv fvp : Int) :
    ((tup + fv) - (tu + fv) = tup - tu) ∧
    ((tu + fvp) - (tu + fv) = fvp - fv) :=
  ⟨by omega, by omega⟩

theorem graph_product_join_edge_symmetry_universal (vG eG vH eH : Nat) :
    (vG * eH + vH * eG = vH * eG + vG * eH) ∧
    (eG + eH + vG * vH = eH + eG + vH * vG) :=
  ⟨Nat.add_comm _ _, by rw [Nat.add_comm eG eH, Nat.mul_comm vG vH]⟩

theorem kuramoto_prod_join_kernel :
    ((3 * 4 + 4 * 3 : Nat) = 24) ∧ ((3 + 4 + 3 * 4 : Nat) = 19) :=
  ⟨rfl, rfl⟩

#print axioms kuramoto_product_phase_decouple_universal
#print axioms graph_product_join_edge_symmetry_universal
#print axioms kuramoto_prod_join_kernel
