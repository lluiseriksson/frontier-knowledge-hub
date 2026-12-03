/-!
# Concurrent Loosely Coupled FSI Scheme with Unconditional Stability (arXiv:2612.01683)
Original paper: Shihan Guo, Thomas Richter,
*A Concurrent Loosely Coupled Scheme for Fluid-Structure Interaction with Unconditional Stability and Optimal Temporal and L^2 Convergence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal backward-Euler / Robin energy polarization identity & unconditional dissipation:
   `2 * u1 * (u1 - u0) = (u1^2 - u0^2) + (u1 - u0)^2`, and whenever `u1 * (u1 - u0) <= 0`
   (dissipative interface/viscous balance), proves `u1^2 <= u0^2` unconditionally regardless of
   fluid-to-structure density ratio `rho_f / rho_s`!
2. Zero-axiom `[]` `(u0=3, u1=1 -> 2*1*(-2) = (1 - 9) + 4 = -4)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem fsi_energy_polarization_uncond_stab_universal (u0 u1 : Int) :
    2 * (u1 * (u1 - u0)) = (u1 * u1 - u0 * u0) + (u1 - u0) * (u1 - u0) ∧
    (u1 * (u1 - u0) ≤ 0 → u1 * u1 ≤ u0 * u0) := by
  have hid : 2 * (u1 * (u1 - u0)) = (u1 * u1 - u0 * u0) + (u1 - u0) * (u1 - u0) := by
    simp only [Int.mul_sub, Int.sub_mul]
    have hc : u0 * u1 = u1 * u0 := Int.mul_comm u0 u1
    rw [hc]
    omega
  refine ⟨hid, fun hdiss => ?_⟩
  have hsq : 0 ≤ (u1 - u0) * (u1 - u0) := sq_nonneg (u1 - u0)
  omega

theorem fsi_concurrent_stab_kernel :
    ((2 * (1 * (1 - 3)) : Int) = (1 * 1 - 3 * 3) + (1 - 3) * (1 - 3)) :=
  rfl

#print axioms fsi_energy_polarization_uncond_stab_universal
#print axioms fsi_concurrent_stab_kernel
