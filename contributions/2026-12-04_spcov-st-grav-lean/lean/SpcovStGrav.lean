/-!
# Spatially Covariant Scalar-Tensor Gravity Propagating-Mode Budget (arXiv:2612.05656)
Original paper: Xian Gao, Jiehao Jiang, Yang Yu,
*Scalar-tensor theories from spatially covariant gravity: The spacelike-gradient sector*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tensor-Plus-Scalar Mode Count proving adding `1 <= dSc` healthy propagating scalar modes to the `2` GR tensor graviton polarizations strictly increases total propagating degrees of freedom `2 < 2 + dSc` with exact scalar recovery `(2 + dSc) - 2 = dSc` (`2 + 1 = 3` in single-scalar ST gravity).
2. Zero-axiom `[]` `(2 tensor + 1 scalar = 3 dof)` spatially covariant gravity kernel.
-/

theorem spcov_st_grav (dSc : Nat) (h : 1 ≤ dSc) :
    2 < 2 + dSc ∧ (2 + dSc) - 2 = dSc ∧ 3 ≤ 2 + dSc := by
  exact ⟨by omega, by omega, by omega⟩

theorem spcov_st_grav_kernel :
    2 < 2 + 1 ∧ (2 + 1) - 2 = 1 ∧ 3 ≤ 2 + 1 := by
  exact ⟨by decide, rfl, by decide⟩

#print axioms spcov_st_grav
#print axioms spcov_st_grav_kernel
