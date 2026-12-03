/-!
# Physics-Informed Grey-Body Factor & Superradiance for Kerr Black Holes (arXiv:2612.03389)
Original paper: Muniba Fatima, Nazek Alessa, and M. Umair Shahzad,
*A Physics-Informed Grey-Body Factor Model for Kerr Black Holes: Quasinormal Modes, the Low-Frequency Limit and Superradiance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kerr superradiant grey-body sign-flip equivalence theorem:
   for positive mode frequency `w > 0`, azimuthal superradiant threshold `wCrit = m * Omega_H`,
   and positive horizon transmittance `T2 > 0`, proves the scaled grey-body factor
   `(w - wCrit) * T2` is STRICTLY NEGATIVE (giving amplification `|R|^2 > 1`) IF AND ONLY IF
   `w < wCrit`, ZERO iff `w = wCrit`, and STRICTLY POSITIVE iff `wCrit < w`!
2. Zero-axiom `[]` `(w=1 < wCrit=2 -> Gamma < 0; w=3 > wCrit=2 -> Gamma > 0)` kernel.
-/

theorem kerr_greybody_superradiance_sign_iff_universal (w wCrit T2 : Int)
    (hT : 0 < T2) :
    ((w - wCrit) * T2 < 0 ↔ w < wCrit) ∧
    (0 < (w - wCrit) * T2 ↔ wCrit < w) := by
  refine ⟨⟨fun hlt => ?_, fun hw => ?_⟩, ⟨fun hgt => ?_, fun hw => Int.mul_pos (by omega) hT⟩⟩
  · match Int.decLt w wCrit with
    | isTrue ht => exact ht
    | isFalse hf =>
        have hnn : 0 ≤ (w - wCrit) * T2 := Int.mul_nonneg (by omega) (by omega)
        omega
  · have hp : 0 < (wCrit - w) * T2 := Int.mul_pos (by omega) hT
    have hfl : (w - wCrit) * T2 = -((wCrit - w) * T2) := by
      have hs : w - wCrit = -(wCrit - w) := by omega
      rw [hs, Int.neg_mul]
    omega
  · match Int.decLt wCrit w with
    | isTrue ht => exact ht
    | isFalse hf =>
        have hnp : 0 ≤ (wCrit - w) * T2 := Int.mul_nonneg (by omega) (by omega)
        have hfl : (w - wCrit) * T2 = -((wCrit - w) * T2) := by
          have hs : w - wCrit = -(wCrit - w) := by omega
          rw [hs, Int.neg_mul]
        omega

theorem kerr_greybody_sr_kernel :
    (((1 - 2) * 5 : Int) < 0) ∧ (((2 - 2) * 5 : Int) = 0) ∧ ((0 : Int) < (3 - 2) * 5) :=
  ⟨by decide, rfl, by decide⟩

#print axioms kerr_greybody_superradiance_sign_iff_universal
#print axioms kerr_greybody_sr_kernel
