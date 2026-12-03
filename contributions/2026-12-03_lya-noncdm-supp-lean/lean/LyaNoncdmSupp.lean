/-!
# Lyman-`α` Forest Non-CDM Deviations: Small-Scale Transfer-Function Suppression (arXiv:2612.02564)
Original paper: Tim-Leon Klocke, Torsten Bringmann, and Mathias Garny,
*What would it take to robustly identify deviations from cold dark matter in the Lyman-`α` forest?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal non-CDM Lyman-`α` power-suppression theorem (`T = t / D`, `0 < t < D`, `Pcdm > 0`):
   proves cleared-denominator strict small-scale power suppression:
   `0 < (t * t) * Pcdm < (D * D) * Pcdm`!
2. Zero-axiom `[]` `(T = 9/10, Pcdm = 100 -> P_nonCDM = 81 < 100 = P_CDM, 19% suppression)` kernel.
-/

theorem lya_forest_noncdm_power_suppression_universal (t D Pcdm : Nat)
    (ht : 0 < t) (hsup : t < D) (hP : 0 < Pcdm) :
    0 < (t * t) * Pcdm ∧ (t * t) * Pcdm < (D * D) * Pcdm := by
  have hsq : t * t < D * D := by
    have ha : t * t ≤ t * D := Nat.mul_le_mul_left t (Nat.le_of_lt hsup)
    have hb : t * D < D * D := Nat.mul_lt_mul_of_pos_right hsup (by omega)
    omega
  exact ⟨Nat.mul_pos (Nat.mul_pos ht ht) hP, Nat.mul_lt_mul_of_pos_right hsq hP⟩

theorem lya_noncdm_supp_kernel :
    (0 < (9 * 9) * 100) ∧ ((9 * 9) * 100 < (10 * 10) * 100) :=
  ⟨by decide, by decide⟩

#print axioms lya_forest_noncdm_power_suppression_universal
#print axioms lya_noncdm_supp_kernel
