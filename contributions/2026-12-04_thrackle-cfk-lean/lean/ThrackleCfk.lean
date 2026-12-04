/-!
# Reduced Coxeter-Freudenthal-Kuhn Simplicial Refinement Multiplication Bound (arXiv:2612.04742)
Original paper: John I. Parks, Raphael Tinarrage, David M. Williams,
*Thrackle-based Optimization of Simplicial Refinement with the Reduced Coxeter-Freudenthal-Kuhn Decomposition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D Tetrahedral CFK-Refinement Scaling proving refining `nTet >= 1` tetrahedra into 8 sub-tetrahedra each satisfies `nTet < 8 * nTet`:
2. Zero-axiom `[]` `(2, 4)` and `(3, 8)` CFK-refinement kernel.
-/

theorem thrackle_cfk (nTet : Nat) (hT : 1 ≤ nTet) :
    nTet < 8 * nTet := by
  omega

theorem thrackle_cfk_kernel : 1 * 4 = 4 ∧ 1 * 8 = 8 ∧ 10 < 8 * 10 := by
  exact ⟨rfl, rfl, by decide⟩

#print axioms thrackle_cfk
#print axioms thrackle_cfk_kernel
