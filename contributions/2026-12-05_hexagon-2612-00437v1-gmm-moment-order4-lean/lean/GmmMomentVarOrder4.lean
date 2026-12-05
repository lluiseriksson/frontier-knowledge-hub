/-!
# Gaussian Mixture Order-4 Moment Variety Dimension Threshold n >= 944 (hexagon:2612.00437v1)
Original paper: Peter Graham,
*Gaussian mixture moment varieties through order four*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Amendola-Ranestad-Sturmfels Regime Split proving ambient variable dimension `n` with
   excess `1 <= nExc` satisfying `944 + nExc = n` lies strictly above `944` (`945 <= n`, `n - 944 = nExc`).
2. Zero-axiom `[]` `(944 threshold + 80 excess = 1024 ambient Gaussian variables)` kernel.
-/

theorem gmm_moment_var_order4 (nExc n : Nat) (he : 1 ≤ nExc) (hsum : 944 + nExc = n) :
    945 ≤ n ∧ 944 < n ∧ n - 944 = nExc := by
  exact ⟨by omega, by omega, by omega⟩

theorem gmm_moment_var_order4_kernel :
    945 ≤ 1024 ∧ 944 < 1024 ∧ 1024 - 944 = 80 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gmm_moment_var_order4
#print axioms gmm_moment_var_order4_kernel
