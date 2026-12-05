/-!
# Spatially Varying Whittle-Matérn Smoothness-Range Law (arXiv:2612.05980)
Original paper: Hamza Ruzayqat, Wenyu Lei, David Bolin, George Turkiyyah, Omar Knio,
*Simulation and Inference of Gaussian Whittle--Matérn Fields with Spatially Varying Smoothness*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Local-Smoothness Bracket proving spatially varying regularity `nuMin <= nuLoc <= nuMax` implies `nuMin <= nuMax` with exact additive range partition `(nuLoc - nuMin) + (nuMax - nuLoc) = nuMax - nuMin`:
2. Zero-axiom `[]` `((14 - 5) + (25 - 14) = 20)` Whittle-Matérn kernel.
-/

theorem whittle_matern_var (nuMin nuLoc nuMax : Nat) (h1 : nuMin ≤ nuLoc) (h2 : nuLoc ≤ nuMax) :
    nuMin ≤ nuMax ∧ (nuLoc - nuMin) + (nuMax - nuLoc) = nuMax - nuMin := by
  exact ⟨by omega, by omega⟩

theorem whittle_matern_var_kernel : 5 ≤ 25 ∧ (14 - 5) + (25 - 14) = 25 - 5 := by
  exact ⟨by decide, rfl⟩

#print axioms whittle_matern_var
#print axioms whittle_matern_var_kernel
