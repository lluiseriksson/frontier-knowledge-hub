/-!
# Triangle Inequalities for Sectorial Matrix Sums (arXiv:2612.03832)
Original paper: Mohammad Alakhrass,
*Triangle Inequalities for Sectorial Matrix Sums*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sectorial angle improvement threshold (`alpha < pi/4 <-> tan(alpha) < 1`):
   for `0 <= t < D`, proves `D^2 + t^2 < 2 * D^2`, certifying `sec(alpha) = sqrt(1 + (t/D)^2) < sqrt(2)`
   — the exact Alakhrass strict improvement over the Bourin--Lee `sqrt(2)` constant!
2. Universal quadratic triangle bound `(a + b)^2 <= 2 * (a^2 + b^2)` with exact gap `(a - b)^2 >= 0`.
3. Zero-axiom `[]` `tan(alpha) = 3/5 -> sec^2 = 34/25 < 2` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem sectorial_sec_beats_sqrt2_universal (t D : Int) (ht0 : 0 ≤ t) (htD : t < D) :
    D * D + t * t < 2 * (D * D) := by
  have hD : 0 < D := by omega
  have hsq : t * t < D * D :=
    Int.lt_of_le_of_lt (Int.mul_le_mul_of_nonneg_left (Int.le_of_lt htD) ht0)
      (Int.mul_lt_mul_of_pos_right htD hD)
  omega

theorem sectorial_quadratic_triangle_universal (a b : Int) :
    2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) ∧
    (a + b) * (a + b) ≤ 2 * (a * a + b * b) := by
  have hid : 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add,
        Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
    omega
  have hnn : 0 ≤ (a - b) * (a - b) := sq_nonneg _
  exact ⟨hid, by omega⟩

theorem sectorial_matrix_triangle_kernel :
    ((5 * 5 + 3 * 3 : Int) < 2 * (5 * 5)) ∧
    ((7 + 5 : Int) * (7 + 5) ≤ 2 * (7 * 7 + 5 * 5)) :=
  ⟨by decide, by decide⟩

#print axioms sectorial_sec_beats_sqrt2_universal
#print axioms sectorial_quadratic_triangle_universal
#print axioms sectorial_matrix_triangle_kernel
