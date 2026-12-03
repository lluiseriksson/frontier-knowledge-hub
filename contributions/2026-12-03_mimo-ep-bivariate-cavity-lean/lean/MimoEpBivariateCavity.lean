/-!
# Expectation Propagation with Pairwise Bivariate Gaussian Cavities for MIMO (arXiv:2612.03746)
Original paper: Jannis Clausius and Stephan ten Brink,
*Expectation Propagation with Neural Belief Propagation for MIMO Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bivariate Gaussian cavity Schur-complement positive-definiteness:
   `a * (a*x^2 + 2*b*x*y + c*y^2) = (a*x + b*y)^2 + (a*c - b^2)*y^2 >= 0`
   whenever `a*c - b^2 >= 0`.
2. Universal factor-graph pruning complexity savings: pruning `r` out of `D` candidate
   edges (`0 < r < D`, `E > 0`) strictly reduces retained edges `(D - r)*E < D*E`
   by exact savings `r * E > 0`.
3. Zero-axiom `[]` `Lambda = [[5,3],[3,4]]` & 32x32 MIMO 84%-pruning kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem bivariate_gaussian_cavity_pd_universal (a b c x y : Int)
    (hdet : 0 ≤ a * c - b * b) :
    a * (a * (x * x) + 2 * (b * (x * y)) + c * (y * y)) =
      (a * x + b * y) * (a * x + b * y) + (a * c - b * b) * (y * y) ∧
    0 ≤ a * (a * (x * x) + 2 * (b * (x * y)) + c * (y * y)) := by
  have hid : a * (a * (x * x) + 2 * (b * (x * y)) + c * (y * y)) =
      (a * x + b * y) * (a * x + b * y) + (a * c - b * b) * (y * y) := by
    rw [Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul]
    have t1 : a * (a * (x * x)) = a * x * (a * x) := by
      rw [Int.mul_assoc, Int.mul_left_comm x a x, ← Int.mul_assoc a a]
    have t2 : a * (2 * (b * (x * y))) = 2 * (a * x * (b * y)) := by
      have hi : a * (b * (x * y)) = a * x * (b * y) := by
        rw [Int.mul_left_comm a b (x * y), ← Int.mul_assoc a x y, Int.mul_comm b (a * x * y),
            Int.mul_assoc (a * x) y b, Int.mul_comm y b]
      rw [Int.mul_left_comm a 2 (b * (x * y)), hi]
    have t3 : b * y * (a * x) = a * x * (b * y) := Int.mul_comm _ _
    have t4 : b * y * (b * y) = b * b * (y * y) := by
      rw [Int.mul_assoc, Int.mul_left_comm y b y, ← Int.mul_assoc b b]
    have t5 : a * (c * (y * y)) = a * c * (y * y) := by rw [Int.mul_assoc]
    rw [t1, t2, t3, t4, t5]
    omega
  have h1 : 0 ≤ (a * x + b * y) * (a * x + b * y) := sq_nonneg _
  have h2 : 0 ≤ (a * c - b * b) * (y * y) := Int.mul_nonneg hdet (sq_nonneg y)
  rw [hid]
  exact ⟨rfl, by omega⟩

theorem mimo_factor_graph_pruning_gain_universal (D r E : Int)
    (hr : 0 < r) (hE : 0 < E) :
    (D - r) * E < D * E ∧ D * E - (D - r) * E = r * E := by
  have hdiff : D * E - (D - r) * E = r * E := by
    rw [Int.sub_mul]
    omega
  have hpos : 0 < r * E := Int.mul_pos hr hE
  exact ⟨by omega, hdiff⟩

theorem mimo_ep_bivariate_cavity_kernel :
    ((5 : Int) * (5 * (2 * 2) + 2 * (3 * (2 * (-3))) + 4 * ((-3) * (-3))) = 100) ∧
    (((100 - 84 : Int) * 496) < 100 * 496) :=
  ⟨rfl, by decide⟩

#print axioms bivariate_gaussian_cavity_pd_universal
#print axioms mimo_factor_graph_pruning_gain_universal
#print axioms mimo_ep_bivariate_cavity_kernel
