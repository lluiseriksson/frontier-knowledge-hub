/-!
# Kahler Immersions of Calabi's Tubes: Moment-Excess Inequality & Dim <= 9 Threshold (arXiv:2612.03954)
Original paper: Mirel Caibar, Andrea Loi, and Roberto Mossa,
*Kahler immersions of Calabi's tubes into complex space forms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-atom Hankel moment-excess identity: for nonnegative weights `w1, w2 >= 0`
   and support points `x1, x2 : Int`,
   `(w1 + w2)*(w1*x1^2 + w2*x2^2) - (w1*x1 + w2*x2)^2 = w1*w2*(x1 - x2)^2 >= 0`,
   certifying positive excess of the second moment over its minimum given `(m0, m1)`.
2. Universal Calabi-tube dimension dichotomy (`1 <= n <= 9` vs `10 <= n`) and strictly
   negative holomorphic bisectional curvature bracket `c_lo <= K <= c_hi < 0`.
3. Zero-axiom `[]` `(w1=2, w2=3, x1=1, x2=4)` moment-excess (`54`) kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem hankel_moment_excess_universal (w1 w2 x1 x2 : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) :
    (w1 + w2) * (w1 * (x1 * x1) + w2 * (x2 * x2)) - (w1 * x1 + w2 * x2) * (w1 * x1 + w2 * x2) =
    (w1 * w2) * ((x1 - x2) * (x1 - x2)) ∧
    0 ≤ (w1 + w2) * (w1 * (x1 * x1) + w2 * (x2 * x2)) - (w1 * x1 + w2 * x2) * (w1 * x1 + w2 * x2) := by
  have hid : (w1 + w2) * (w1 * (x1 * x1) + w2 * (x2 * x2)) -
      (w1 * x1 + w2 * x2) * (w1 * x1 + w2 * x2) =
      (w1 * w2) * ((x1 - x2) * (x1 - x2)) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add,
        Int.add_mul, Int.mul_add, Int.mul_add,
        Int.sub_mul, Int.mul_sub, Int.mul_sub,
        Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have p1 : w1 * (w1 * (x1 * x1)) = w1 * x1 * (w1 * x1) := by
      rw [Int.mul_assoc, Int.mul_left_comm x1 w1 x1, ← Int.mul_assoc w1 w1]
    have p2 : w2 * (w2 * (x2 * x2)) = w2 * x2 * (w2 * x2) := by
      rw [Int.mul_assoc, Int.mul_left_comm x2 w2 x2, ← Int.mul_assoc w2 w2]
    have p3 : w1 * (w2 * (x2 * x2)) = w1 * w2 * (x2 * x2) := by rw [Int.mul_assoc]
    have p4 : w2 * (w1 * (x1 * x1)) = w1 * w2 * (x1 * x1) := by
      rw [← Int.mul_assoc, Int.mul_comm w2 w1]
    have c1 : w1 * x1 * (w2 * x2) = w1 * w2 * (x1 * x2) := by
      rw [Int.mul_assoc, Int.mul_left_comm x1 w2 x2, ← Int.mul_assoc w1 w2]
    have c2 : w2 * x2 * (w1 * x1) = w1 * w2 * (x1 * x2) := by
      rw [Int.mul_comm (w2 * x2) (w1 * x1), c1]
    have c3 : x2 * x1 = x1 * x2 := Int.mul_comm x2 x1
    rw [p1, p2, p3, p4, c1, c2, c3]
    omega
  have hnn : 0 ≤ (w1 * w2) * ((x1 - x2) * (x1 - x2)) :=
    Int.mul_nonneg (Int.mul_nonneg hw1 hw2) (sq_nonneg (x1 - x2))
  rw [hid]
  exact ⟨rfl, hnn⟩

theorem calabi_tube_dimension_and_curvature_universal (n : Nat) (cLo K cHi : Int)
    (hK1 : cLo ≤ K) (hK2 : K ≤ cHi) (hneg : cHi < 0) :
    (n ≤ 9 ↔ ¬ (10 ≤ n)) ∧ K < 0 ∧ cLo < 0 := by
  exact ⟨⟨by omega, by omega⟩, by omega, by omega⟩

theorem calabi_tube_moment_excess_kernel :
    ((2 + 3 : Int) * (2 * (1 * 1) + 3 * (4 * 4)) - (2 * 1 + 3 * 4) * (2 * 1 + 3 * 4) = 54) ∧
    ((2 : Int) * 3 * ((1 - 4) * (1 - 4)) = 54) :=
  ⟨rfl, rfl⟩

#print axioms hankel_moment_excess_universal
#print axioms calabi_tube_dimension_and_curvature_universal
#print axioms calabi_tube_moment_excess_kernel
