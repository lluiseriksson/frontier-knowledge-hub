/-!
# MeerKAT Spectropolarimetry of `NGC 1044`: Faraday Rotation `λ²` Scaling (arXiv:2612.03688)
Original paper: L. Clews, J. H. Croston, Y. Gong, M. J. Hardcastle, H. Dickinson, and B. Mingo,
*A MeerKAT spectropolarimetric investigation of the tailed FRI radio galaxy `NGC 1044`*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Faraday rotation-measure `λ²` sign-preservation theorem (`Δχ = RM * (λ1² - λ2²)`):
   for positive radio wavelengths `0 < lam2 < lam1` and positive rotation measure `RM > 0`,
   proves strict squared-wavelength separation `lam2² < lam1²` AND strictly positive polarization
   angle rotation `0 < RM * (lam1² - lam2²)`!
2. Zero-axiom `[]` `(lam2 = 11, lam1 = 23, RM = 10 -> Δχ = 10 * (529 - 121) = 4080 > 0)` kernel.
-/

theorem faraday_rotation_measure_lam2_universal (RM lam1 lam2 : Nat)
    (hRM : 0 < RM) (hl2 : 0 < lam2) (hlam : lam2 < lam1) :
    lam2 * lam2 < lam1 * lam1 ∧ 0 < RM * (lam1 * lam1 - lam2 * lam2) := by
  have hsq : lam2 * lam2 < lam1 * lam1 := by
    have ha : lam2 * lam2 ≤ lam2 * lam1 := Nat.mul_le_mul_left lam2 (Nat.le_of_lt hlam)
    have hb : lam2 * lam1 < lam1 * lam1 := Nat.mul_lt_mul_of_pos_right hlam (by omega)
    omega
  exact ⟨hsq, Nat.mul_pos hRM (by omega)⟩

theorem meerkat_faraday_rm_kernel :
    (11 * 11 < 23 * 23) ∧ (10 * (23 * 23 - 11 * 11) = 4080) :=
  ⟨by decide, rfl⟩

#print axioms faraday_rotation_measure_lam2_universal
#print axioms meerkat_faraday_rm_kernel
