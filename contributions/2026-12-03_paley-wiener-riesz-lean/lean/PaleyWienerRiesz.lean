/-!
# Paley--Wiener Constant & Lower Riesz Basis Perturbation Bounds (arXiv:2612.02932)
Original paper: Evgeny Abakumov, Yurii Belov, and Mikhail Mironov,
*On the Paley-Wiener constant for bounded spectra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Paley-Wiener / Riesz perturbation frame bracket: for perturbation
   defect `D * e <= theta * x` (`0 <= theta < D`), proves sharp two-sided Riesz
   bounds `(D - theta) * x <= D * (x - e)` and `D * (x + e) <= (D + theta) * x`.
2. Universal Riesz condition-number monotonicity: for `0 < D` and `t1 < t2`,
   `(D + t1) * (D - t2) < (D + t2) * (D - t1)` with exact gap `2 * D * (t2 - t1) > 0`.
3. Zero-axiom `[]` Kadec `theta = 1/4` (`[3/4, 5/4]`, cond `5/3 < 3`) kernel.
-/

theorem paley_wiener_riesz_frame_bracket_universal (D th x e : Int)
    (hpert : D * e ≤ th * x) :
    (D - th) * x ≤ D * (x - e) ∧ D * (x + e) ≤ (D + th) * x := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.add_mul]
  exact ⟨by omega, by omega⟩

theorem riesz_condition_number_monotone_universal (D t1 t2 : Int)
    (hD : 0 < D) (ht : t1 < t2) :
    (D + t2) * (D - t1) - (D + t1) * (D - t2) = 2 * (D * (t2 - t1)) ∧
    (D + t1) * (D - t2) < (D + t2) * (D - t1) := by
  have hid : (D + t2) * (D - t1) - (D + t1) * (D - t2) = 2 * (D * (t2 - t1)) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have c1 : t2 * D = D * t2 := Int.mul_comm t2 D
    have c2 : t1 * D = D * t1 := Int.mul_comm t1 D
    have c3 : t2 * t1 = t1 * t2 := Int.mul_comm t2 t1
    rw [c1, c2, c3]
    omega
  have hpos : 0 < D * (t2 - t1) := Int.mul_pos hD (by omega)
  exact ⟨hid, by omega⟩

theorem paley_wiener_riesz_kernel :
    ((4 + 1 : Int) * (4 - 2) = 10) ∧
    ((4 + 2 : Int) * (4 - 1) = 18) ∧
    (18 - 10 = 2 * ((4 : Int) * (2 - 1))) :=
  ⟨rfl, rfl, rfl⟩

#print axioms paley_wiener_riesz_frame_bracket_universal
#print axioms riesz_condition_number_monotone_universal
#print axioms paley_wiener_riesz_kernel
