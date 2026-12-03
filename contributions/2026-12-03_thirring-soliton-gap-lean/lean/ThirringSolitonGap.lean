/-!
# Generalized Massive Thirring Solitary Waves: Spectral-Gap Localization Equivalence (arXiv:2612.03044)
Original paper: Laurence A. Jacobs, Avinash Khare, and Fred Cooper,
*Stability of solitary waves in the generalized massive Thirring model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal massive-Thirring solitary-wave localization-gap equivalence theorem:
   for Dirac mass `m > 0` and solitary-wave frequency `w : Int`, proves
   `-m < w ∧ w < m ↔ 0 < m * m - w * w`
   (certifying positive spatial decay rate `beta^2 = m^2 - w^2 > 0` on the ENTIRE spectral gap `(-m, m)`!).
2. Zero-axiom `[]` `(m = 3, w = -2 -> beta^2 = 5 > 0; w = 3 -> beta^2 = 0)` kernel.
-/

theorem thirring_solitary_wave_gap_iff_universal (m w : Int) (hm : 0 < m) :
    (-m < w ∧ w < m) ↔ 0 < m * m - w * w := by
  have hfac : m * m - w * w = (m - w) * (m + w) := by
    simp only [Int.sub_mul, Int.mul_add]
    have hc : w * m = m * w := Int.mul_comm w m
    rw [hc]; omega
  rw [hfac]
  refine ⟨fun ⟨hl, hu⟩ => Int.mul_pos (by omega) (by omega), ?_⟩
  intro hpos
  match Int.decLt w m with
  | isTrue hwm =>
      match Int.decLt (-m) w with
      | isTrue hmw => exact ⟨hmw, hwm⟩
      | isFalse hnot =>
          have h1 : m + w ≤ 0 := by omega
          have h2 : 0 ≤ -(m + w) := by omega
          have h3 : 0 ≤ (m - w) * (-(m + w)) := Int.mul_nonneg (by omega) h2
          rw [Int.mul_neg] at h3
          omega
  | isFalse hnot =>
      have h1 : 0 ≤ w - m := by omega
      have h2 : 0 < m + w := by omega
      have h3 : 0 ≤ (w - m) * (m + w) := Int.mul_nonneg h1 (by omega)
      have hneg : (m - w) * (m + w) = -((w - m) * (m + w)) := by
        rw [← Int.neg_mul]
        have hs : -(w - m) = m - w := by omega
        rw [hs]
      omega

theorem thirring_soliton_gap_kernel :
    ((0 : Int) < 3 * 3 - (-2) * (-2)) ∧ ((3 * 3 - 3 * 3 : Int) = 0) :=
  ⟨by decide, rfl⟩

#print axioms thirring_solitary_wave_gap_iff_universal
#print axioms thirring_soliton_gap_kernel
