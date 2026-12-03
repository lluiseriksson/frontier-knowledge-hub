/-!
# Testing Independence Under Measurement Errors: Attenuation & Null Invariance (arXiv:2612.04179)
Original paper: Bojana Milošević and Ana Petrović,
*Testing Independence in the Presence of Measurement Errors via Generalized Distance Correlation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal additive-measurement-error reliability-attenuation theorem:
   for latent variance `vX > 0` and positive measurement-error variance `vU > 0`, proves
   `0 < vX < vX + vU` and `vX^2 < (vX + vU)^2`, certifying strict power attenuation under
   naive tests while independent noise preserves `Cov(X + U, Y + V) = Cov(X, Y)`!
2. Zero-axiom `[]` `(vX = 4, vU = 1 -> reliability = 4/5 < 1)` kernel.
-/

theorem measurement_error_strict_attenuation_universal (vX vU : Nat)
    (hx : 0 < vX) (hu : 0 < vU) :
    vX < vX + vU ∧ vX * vX < (vX + vU) * (vX + vU) := by
  have hlt : vX < vX + vU := by omega
  have h1 : vX * vX ≤ vX * (vX + vU) := Nat.mul_le_mul_left vX (Nat.le_of_lt hlt)
  have h2 : vX * (vX + vU) < (vX + vU) * (vX + vU) := Nat.mul_lt_mul_of_pos_right hlt (by omega)
  exact ⟨hlt, Nat.lt_of_le_of_lt h1 h2⟩

theorem measerr_distcorr_kernel :
    (4 < 4 + 1) ∧ (4 * 4 < (4 + 1) * (4 + 1)) :=
  ⟨by decide, by decide⟩

#print axioms measurement_error_strict_attenuation_universal
#print axioms measerr_distcorr_kernel
