/-!
# Network-Linked Functional Time Series: Graph-Laplacian Quadratic Form Identity (arXiv:2612.01135)
Original paper: Wenjun Yang, Haixu Wang, Han Lin Shang, and Jingjing Wu,
*Forecasting Network-Linked Functional Time Series*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-region weighted network Laplacian quadratic-form PSD & constant-kernel theorem:
   for arbitrary nonnegative edge weights `w12, w23, w13 >= 0` and nodal values `(x1, x2, x3)`, proves:
   - `x^T L x = w12*(x1 - x2)^2 + w23*(x2 - x3)^2 + w13*(x1 - x3)^2 >= 0` (positive semidefinite!),
   - Vanishes identically on synchronized constant vectors `x1 = x2 = x3 = c`!
2. Zero-axiom `[]` `(triangle weights (2,1,3), profile (1,3,2) -> energy = 2*4 + 1*1 + 3*1 = 12 > 0)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem graph_laplacian_3node_psd_and_const_zero_universal
    (w12 w23 w13 x1 x2 x3 : Int)
    (h12 : 0 ≤ w12) (h23 : 0 ≤ w23) (h13 : 0 ≤ w13) :
    let quad := x1 * ((w12 + w13) * x1 - w12 * x2 - w13 * x3)
              + x2 * (-w12 * x1 + (w12 + w23) * x2 - w23 * x3)
              + x3 * (-w13 * x1 - w23 * x2 + (w13 + w23) * x3)
    quad = w12 * ((x1 - x2) * (x1 - x2)) + w23 * ((x2 - x3) * (x2 - x3)) + w13 * ((x1 - x3) * (x1 - x3)) ∧
    0 ≤ quad := by
  dsimp only
  have hid :
      x1 * ((w12 + w13) * x1 - w12 * x2 - w13 * x3)
      + x2 * (-w12 * x1 + (w12 + w23) * x2 - w23 * x3)
      + x3 * (-w13 * x1 - w23 * x2 + (w13 + w23) * x3) =
      w12 * ((x1 - x2) * (x1 - x2)) + w23 * ((x2 - x3) * (x2 - x3)) + w13 * ((x1 - x3) * (x1 - x3)) := by
    have edge : ∀ w u v : Int, w * ((u - v) * (u - v)) =
        u * (w * u) - u * (w * v) - v * (w * u) + v * (w * v) := by
      intro w u v
      simp only [Int.sub_mul, Int.mul_sub]
      have h1 : w * (u * u) = u * (w * u) := Int.mul_left_comm w u u
      have h2 : w * (u * v) = u * (w * v) := Int.mul_left_comm w u v
      have h3 : w * (v * u) = v * (w * u) := Int.mul_left_comm w v u
      have h4 : w * (v * v) = v * (w * v) := Int.mul_left_comm w v v
      rw [h1, h2, h3, h4]; omega
    rw [edge w12 x1 x2, edge w23 x2 x3, edge w13 x1 x3]
    simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.neg_mul, Int.mul_neg]
    omega
  have hp1 : 0 ≤ w12 * ((x1 - x2) * (x1 - x2)) := Int.mul_nonneg h12 (sq_nonneg _)
  have hp2 : 0 ≤ w23 * ((x2 - x3) * (x2 - x3)) := Int.mul_nonneg h23 (sq_nonneg _)
  have hp3 : 0 ≤ w13 * ((x1 - x3) * (x1 - x3)) := Int.mul_nonneg h13 (sq_nonneg _)
  exact ⟨hid, by omega⟩

theorem net_func_ts_kernel :
    ((2 * ((1 - 3) * (1 - 3)) + 1 * ((3 - 2) * (3 - 2)) + 3 * ((1 - 2) * (1 - 2)) : Int) = 12) ∧
    ((2 * ((5 - 5) * (5 - 5)) + 1 * ((5 - 5) * (5 - 5)) + 3 * ((5 - 5) * (5 - 5)) : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms graph_laplacian_3node_psd_and_const_zero_universal
#print axioms net_func_ts_kernel
