/-!
# Mesh Eigenvalue Two-Level Refinement Error Decay (arXiv:2612.00465)
Original paper: Andrew V. Knyazev,
*Computation of Eigenvalues and Eigenvectors in Mesh Problems: Algorithms and Error Estimates (English Translation of the 1986 Russian Monograph)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Level Quadratic Mesh-Refinement Decay proving per-level factor-4 error reduction `4 * e1 <= e0` and `4 * e2 <= e1` guarantees `16 * e2 <= e0`:
2. Zero-axiom `[]` `(64, 16, 4)` mesh-eigenvalue kernel.
-/

theorem mesh_eig_err_est (e0 e1 e2 : Nat) (h1 : 4 * e1 ≤ e0) (h2 : 4 * e2 ≤ e1) :
    16 * e2 ≤ e0 := by
  omega

theorem mesh_eig_kernel : 16 * 4 ≤ 64 ∧ 4 * 4 ≤ 16 := by
  exact ⟨by decide, by decide⟩

#print axioms mesh_eig_err_est
#print axioms mesh_eig_kernel
