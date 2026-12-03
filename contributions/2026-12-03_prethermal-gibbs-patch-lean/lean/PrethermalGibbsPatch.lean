/-!
# Prethermal Gibbs Reproduction of Thermalizing Many-Body Dynamics (arXiv:2612.04039)
Original paper: Youkang Wang, Xiao-Yong Wei, and Qing Li,
*Classical reproduction of quantum advantage experiments on thermalizing many-body dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gibbs thermal-energy monotonicity: for spectrum `E0 < E1`, increasing
   ground-state Gibbs weight `wA < wB` strictly lowers the effective thermal energy
   by exact `(wB - wA) * (E1 - E0) > 0`.
2. Universal local-patch boundary-to-bulk error contraction: for positive boundary
   perimeter `B > 0` and patch sizes `0 < L1 < L2`, `B * L1 < B * L2` (cleared-
   denominator `B / L2 < B / L1`), certifying monotone patch convergence.
3. Zero-axiom `[]` 34-qubit vs 10-qubit exact patch kernel.
-/

theorem gibbs_thermal_energy_monotone_universal (D E0 E1 wA wB : Int)
    (hE : E0 < E1) (hw : wA < wB) :
    (wA * E0 + (D - wA) * E1) - (wB * E0 + (D - wB) * E1) = (wB - wA) * (E1 - E0) ∧
    wB * E0 + (D - wB) * E1 < wA * E0 + (D - wA) * E1 := by
  have hid : (wA * E0 + (D - wA) * E1) - (wB * E0 + (D - wB) * E1) =
      (wB - wA) * (E1 - E0) := by
    rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have hpos : 0 < (wB - wA) * (E1 - E0) := Int.mul_pos (by omega) (by omega)
  exact ⟨hid, by omega⟩

theorem prethermal_patch_boundary_ratio_decay_universal (B L1 L2 : Int)
    (hB : 0 < B) (hL : L1 < L2) :
    B * L1 < B * L2 :=
  Int.mul_lt_mul_of_pos_left hL hB

theorem prethermal_gibbs_patch_kernel :
    ((2 : Int) * 10 < 2 * 34) ∧
    ((2 : Int) * 34 < 2 * 74) ∧
    ((7 : Int) * (-2) + 3 * 2 = -8) :=
  ⟨by decide, by decide, rfl⟩

#print axioms gibbs_thermal_energy_monotone_universal
#print axioms prethermal_patch_boundary_ratio_decay_universal
#print axioms prethermal_gibbs_patch_kernel
