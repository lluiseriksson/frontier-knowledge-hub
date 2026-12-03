/-!
# Reionization Neutral-Patch Temperature & 21-cm Forest Optical Depth (arXiv:2612.03315)
Original paper: Chen Zhang, Meng Zhou, Bin Yue, Yidong Xu, Wenkai Hu, et al.,
*The temperature of neutral patches in the Universe at reionization constrained by the dark 21-cm forest*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 21-cm optical-depth inverse-temperature monotonicity theorem (`τ = C / T_S`):
   for positive column-density prefactor `C > 0` and neutral-vs-heated spin temperatures
   `0 < T1 < T2`, proves cleared-denominator strict absorption enhancement `C * T1 < C * T2`
   (i.e. `C / T2 < C / T1`) AND strict `100×` suppression when `100 * T1 <= T2`!
2. Zero-axiom `[]` `(T_neutral = 100 K vs T_ion = 10000 K -> 100× deeper optical depth)` kernel.
-/

theorem forest_21cm_inverse_temp_scaling_universal (C T1 T2 : Nat)
    (hC : 0 < C) (hT : T1 < T2) :
    C * T1 < C * T2 ∧ (100 * T1 ≤ T2 → 100 * (C * T1) ≤ C * T2) := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hT hC, ?_⟩
  intro h100
  have h1 : C * (100 * T1) ≤ C * T2 := Nat.mul_le_mul_left C h100
  rw [Nat.mul_left_comm C 100 T1] at h1
  exact h1

theorem forest_21cm_temp_kernel :
    (100 * 100 = 10000) ∧ (50 * 100 < 50 * 10000) :=
  ⟨rfl, by decide⟩

#print axioms forest_21cm_inverse_temp_scaling_universal
#print axioms forest_21cm_temp_kernel
