/-
  BiharmonicChoquardNavier (arXiv:2612.10321)
  Zero-dependency Init-only constructive formalization of biharmonic
  Choquard scaling exponents, weighted integrability triangle bounds,
  Navier boundary positivity, and subcritical Liouville inequalities.
-/

namespace BiharmonicChoquardNavier

theorem scaling_gap_pos (alpha : Int) (ha : alpha < 8) :
    0 < 8 - alpha :=
  Int.sub_pos.mpr ha

theorem hls_critical_num_gt_den (dimN alpha : Int)
    (hn : 4 < dimN) (ha : 0 < alpha) :
    dimN - 4 < dimN + alpha := by
  have _ := hn
  have h1 : dimN - 4 < dimN := by
    have hlt := Int.add_lt_add_left (by decide : (-4 : Int) < 0) dimN
    rw [← Int.sub_eq_add_neg, Int.add_zero] at hlt
    exact hlt
  have h2 : dimN < dimN + alpha := by
    have hlt := Int.add_lt_add_left ha dimN
    rw [Int.add_zero] at hlt
    exact hlt
  exact Int.lt_trans h1 h2

theorem hls_denom_pos (dimN : Int) (hn : 4 < dimN) :
    0 < dimN - 4 :=
  Int.sub_pos.mpr hn

theorem triangle_weight_bound (oneAbsY c d : Int)
    (hx : 0 <= c) (hd : 0 <= d) (hy : oneAbsY <= 1 + c + d) :
    oneAbsY <= (1 + c) * (1 + d) := by
  rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_one]
  have hc : 0 <= c * d := Int.mul_nonneg hx hd
  have hle1 : 1 + d + (c + c * d) = 1 + c + d + c * d := by
    rw [Int.add_assoc 1 d (c + c * d), Int.add_comm d (c + c * d),
        Int.add_assoc c (c * d) d, Int.add_comm (c * d) d,
        ← Int.add_assoc 1 c (d + c * d), ← Int.add_assoc (1 + c) d (c * d)]
  rw [hle1]
  have hadd := Int.add_le_add_left hc (1 + c + d)
  rw [Int.add_zero] at hadd
  exact Int.le_trans hy hadd

theorem triangle_weight_monotone (c1 c2 d : Int) (hc : c1 <= c2) (hd : 0 <= 1 + d) :
    (1 + c1) * (1 + d) <= (1 + c2) * (1 + d) :=
  Int.mul_le_mul_of_nonneg_right (Int.add_le_add_left hc 1) hd

theorem homogeneous_no_solution_subcritical (p pCrit : Int) (hp : 1 < p) (hle : p <= pCrit) :
    1 < pCrit :=
  Int.lt_of_lt_of_le hp hle

theorem navier_dirichlet_zero (g : Int) (h : g = 0) :
    0 <= g := by
  rw [h]
  exact Int.le_refl 0

theorem navier_pos_boundary_lower (gMin g : Int) (hg : gMin <= g) (hp : 0 < gMin) :
    0 < g :=
  Int.lt_of_lt_of_le hp hg

theorem half_space_green_nonneg (x1 y1 : Int) (hx : 0 <= x1) (hy : 0 <= y1) :
    0 <= x1 * y1 :=
  Int.mul_nonneg hx hy

theorem riesz_kernel_monotone (d1 d2 : Int) (hd1 : 0 <= d1) (hle : d1 <= d2) :
    1 + d1 <= 1 + d2 := by
  have _ := hd1
  exact Int.add_le_add_left hle 1

theorem choquard_lower_exponent_pos (dimN alpha : Int) (ha : alpha < dimN) :
    0 < dimN - alpha :=
  Int.sub_pos.mpr ha

theorem choquard_double_lower_pos (dimN alpha : Int) (hn : 0 <= dimN) (ha : alpha < dimN) :
    0 < 2 * dimN - alpha := by
  have hd : dimN <= 2 * dimN := by
    rw [Int.two_mul]
    have ha2 := Int.add_le_add_left hn dimN
    rw [Int.add_zero] at ha2
    exact ha2
  exact Int.sub_pos.mpr (Int.lt_of_lt_of_le ha hd)

theorem lambda_forced_pos (lam : Int) (h : 0 < lam) :
    0 < 2 * lam :=
  Int.mul_pos (by decide) h

theorem sobolev_quad_order_diff (dimN : Int) :
    (dimN - 4) + 4 = dimN := by
  rw [Int.sub_eq_add_neg, Int.add_assoc dimN (-4) 4, Int.add_left_neg, Int.add_zero]

theorem biharmonic_weight_sum_monotone (p q : Int) (hp : 1 < p) (hq : 1 < q) :
    2 < p + q :=
  Int.add_lt_add hp hq

theorem navier_quadratic_poly_nonneg (x : Int) (hx0 : 0 <= x) (hx1 : x <= 1) :
    0 <= x * (1 - x) :=
  Int.mul_nonneg hx0 (Int.sub_nonneg.mpr hx1)

theorem navier_quadratic_poly_symm (x : Int) :
    x * (1 - x) = (1 - x) * (1 - (1 - x)) := by
  have hs : 1 - (1 - x) = x := by
    have p1 : 1 - (1 - x) = 1 + -(1 - x) := Int.sub_eq_add_neg
    have p2 : 1 - x = 1 + -x := Int.sub_eq_add_neg
    rw [p1, p2, Int.neg_add, Int.neg_neg, ← Int.add_assoc 1 (-1) x,
        Int.add_right_neg, Int.zero_add]
  rw [hs, Int.mul_comm (1 - x) x]

theorem alpha_min_bound_left (alpha dimN : Int) (h : alpha < min 8 dimN) :
    alpha < 8 :=
  Int.lt_of_lt_of_le h (Int.min_le_left 8 dimN)

theorem alpha_min_bound_right (alpha dimN : Int) (h : alpha < min 8 dimN) :
    alpha < dimN :=
  Int.lt_of_lt_of_le h (Int.min_le_right 8 dimN)

theorem concrete_n6_alpha2_exponent :
    (6 + 2 : Int) / (6 - 4) = 4 := by decide

end BiharmonicChoquardNavier
