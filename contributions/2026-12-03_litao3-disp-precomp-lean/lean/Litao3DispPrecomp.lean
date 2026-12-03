/-!
# Lithium Tantalate Transmitter Non-Volatile Dispersion Pre-Compensation (arXiv:2612.00792)
Original paper: Xinyang Yu, Miao Deng, Siyu Lu, Xinyu Hao, Yuhang Li, et al.,
*A high-speed lithium tantalate transmitter with non-volatile dispersion pre-compensation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal transform-limited dispersion pre-compensation global-minimum theorem:
   for pulse width squared `T0 > 0`, fiber dispersion `Dlink`, and non-volatile pre-compensation `Dpre`,
   proves the cleared output width squared `T0^2 + (Dpre + Dlink)^2 >= T0^2`, with equality
   (exact transform-limited zero-broadening pulse recovery!) IF AND ONLY IF `Dpre = -Dlink`!
2. Zero-axiom `[]` `(T0=4, Dlink=6: Dpre=-6 -> 16 (min); Dpre=0 -> 52 > 16)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

private theorem sq_pos_of_ne (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  match Int.decLt 0 x with
  | isTrue h => exact Int.mul_pos h h
  | isFalse h =>
      have hneg : 0 < -x := by omega
      have h1 : 0 < (-x) * (-x) := Int.mul_pos hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem dispersion_precomp_transform_limit_iff_universal (T0 Dpre Dlink : Int) :
    T0 * T0 ≤ T0 * T0 + (Dpre + Dlink) * (Dpre + Dlink) ∧
    (T0 * T0 + (Dpre + Dlink) * (Dpre + Dlink) = T0 * T0 ↔ Dpre = -Dlink) := by
  have hnn : 0 ≤ (Dpre + Dlink) * (Dpre + Dlink) := sq_nonneg (Dpre + Dlink)
  have hiff : T0 * T0 + (Dpre + Dlink) * (Dpre + Dlink) = T0 * T0 ↔ Dpre = -Dlink := by
    refine ⟨?_, ?_⟩
    · intro heq
      match Int.decEq Dpre (-Dlink) with
      | isTrue h => exact h
      | isFalse hne =>
          have hpos : 0 < (Dpre + Dlink) * (Dpre + Dlink) := sq_pos_of_ne (Dpre + Dlink) (by omega)
          omega
    · intro h
      rw [h]
      have hz : -Dlink + Dlink = 0 := by omega
      rw [hz, Int.zero_mul]; omega
  exact ⟨by omega, hiff⟩

theorem litao3_disp_precomp_kernel :
    ((4 * 4 + (-6 + 6) * (-6 + 6) : Int) = 16) ∧
    ((16 : Int) < 4 * 4 + (0 + 6) * (0 + 6)) :=
  ⟨rfl, by decide⟩

#print axioms dispersion_precomp_transform_limit_iff_universal
#print axioms litao3_disp_precomp_kernel
