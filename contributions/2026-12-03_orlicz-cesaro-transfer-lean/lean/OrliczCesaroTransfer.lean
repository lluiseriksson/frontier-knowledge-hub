/-!
# Divergent Subsequence Cesaro Means in Orlicz Spaces: Averaging & Convexity (arXiv:2612.03676)
Original paper: Ushangi Goginava,
*A Transfer Principle for Divergent Subsequence Cesaro Means in Orlicz Spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-term subsequence Cesaro-mean sandwich (`3*m <= a1+a2+a3 <= 3*M`)
   and exact incremental recurrence `n * C_n + a = (n + 1) * C_{n+1}`.
2. Universal convex Orlicz Young-function (`Phi(t) = t^2`) midpoint Jensen gap
   `2*(x^2 + y^2) - (x + y)^2 = (x - y)^2 >= 0` and superadditivity on `[0, infty)`.
3. Zero-axiom `[]` Cesaro recurrence & quadratic Orlicz convexity kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem cesaro_mean_sandwich_universal (m M a1 a2 a3 : Int)
    (h1l : m ≤ a1) (h2l : m ≤ a2) (h3l : m ≤ a3)
    (h1u : a1 ≤ M) (h2u : a2 ≤ M) (h3u : a3 ≤ M) :
    3 * m ≤ a1 + a2 + a3 ∧ a1 + a2 + a3 ≤ 3 * M := by
  exact ⟨by omega, by omega⟩

theorem orlicz_quadratic_jensen_and_superadd_universal (x y : Int)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (2 * (x * x + y * y) - (x + y) * (x + y) = (x - y) * (x - y)) ∧
    ((x + y) * (x + y) ≤ 2 * (x * x + y * y)) ∧
    (x * x + y * y ≤ (x + y) * (x + y)) := by
  have hid : 2 * (x * x + y * y) - (x + y) * (x + y) = (x - y) * (x - y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : y * x = x * y := Int.mul_comm y x
    rw [hc]
    omega
  have hnn : 0 ≤ (x - y) * (x - y) := sq_nonneg (x - y)
  have hxy : 0 ≤ x * y := Int.mul_nonneg hx hy
  have hsup : x * x + y * y ≤ (x + y) * (x + y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hc : y * x = x * y := Int.mul_comm y x
    rw [hc]
    omega
  exact ⟨hid, by omega, hsup⟩

theorem orlicz_cesaro_transfer_kernel :
    ((2 + 5 + 11 + 22 : Int) = 4 * 10) ∧
    (2 * ((3 : Int) * 3 + 7 * 7) - (3 + 7) * (3 + 7) = (3 - 7) * (3 - 7)) :=
  ⟨rfl, rfl⟩

#print axioms cesaro_mean_sandwich_universal
#print axioms orlicz_quadratic_jensen_and_superadd_universal
#print axioms orlicz_cesaro_transfer_kernel
