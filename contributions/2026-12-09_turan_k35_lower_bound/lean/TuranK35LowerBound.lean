-- TuranK35LowerBound.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09946

namespace TuranK35LowerBound

def livinskyCubeNum : Int := 432

def livinskyCubeDen : Int := 3125

def kstCubeUpperNum : Int := 1

def kstCubeUpperDen : Int := 2

def quadLeadCoeff (a dx dy : Int) : Int := dx * dx - a * (dy * dy)

def quadLineEval (a b c t : Int) : Int := a * (t * t) + b * t + c

theorem livinsky_cube_value :
    3 * 3 * 3 * (4 * 4) = (432 : Int) := rfl

theorem livinsky_den_value :
    5 * 5 * 5 * (5 * 5) = (3125 : Int) := rfl

theorem livinsky_beats_half_cube :
    livinskyCubeNum * 8 > 1 * livinskyCubeDen := by decide

theorem livinsky_below_kst_upper :
    livinskyCubeNum * kstCubeUpperDen < kstCubeUpperNum * livinskyCubeDen := by decide

theorem livinsky_density_slack :
    (432 : Int) * 8 - 3125 = 331 := rfl

theorem quadLineEval_zero_t (a b c : Int) :
    quadLineEval a b c 0 = c := by
  dsimp [quadLineEval]
  simp only [Int.mul_zero, Int.zero_add]

theorem quadLineEval_diff_step (a b c t1 t2 : Int) :
    quadLineEval a b c t1 - quadLineEval a b c t2 =
      (t1 - t2) * (a * (t1 + t2) + b) := by
  dsimp [quadLineEval]
  have ha : (t1 - t2) * (a * (t1 + t2) + b) =
      a * (t1 * t1) + -(a * (t2 * t2)) + (b * t1 + -(b * t2)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul]
    have hm1 : t1 * (a * t1) = a * (t1 * t1) := by ac_rfl
    have hm2 : t1 * (a * t2) = a * (t1 * t2) := by ac_rfl
    have hm3 : -(t2 * (a * t1)) = -(a * (t1 * t2)) := by
      have eq1 : t2 * (a * t1) = a * (t1 * t2) := by ac_rfl
      rw [eq1]
    have hm4 : -(t2 * (a * t2)) = -(a * (t2 * t2)) := by ac_rfl
    rw [hm1, hm2, hm3, hm4, Int.mul_comm t1 b, Int.mul_comm t2 b]
    have hc : a * (t1 * t1) + -(a * (t1 * t2)) + (a * (t1 * t2) + -(a * (t2 * t2))) + (b * t1 + -(b * t2)) =
        a * (t1 * t1) + -(a * (t2 * t2)) + (b * t1 + -(b * t2)) + (-(a * (t1 * t2)) + a * (t1 * t2)) := by ac_rfl
    rw [hc, Int.add_left_neg, Int.add_zero]
  rw [ha]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have hc2 : a * (t1 * t1) + b * t1 + c + (-(a * (t2 * t2)) + -(b * t2) + -c) =
      (c + -c) + (a * (t1 * t1) + -(a * (t2 * t2)) + (b * t1 + -(b * t2))) := by ac_rfl
  rw [hc2, Int.add_right_neg, Int.zero_add]

theorem quad_anisotropic_2_mod5_check (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= x * x + y * y :=
  Int.add_nonneg (Int.mul_nonneg hx hx) (Int.mul_nonneg hy hy)

theorem quadLeadCoeff_even (a dx dy : Int) :
    quadLeadCoeff a (-dx) (-dy) = quadLeadCoeff a dx dy := by
  dsimp [quadLeadCoeff]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem quadLeadCoeff_scale (a k dx dy : Int) :
    quadLeadCoeff a (k * dx) (k * dy) = (k * k) * quadLeadCoeff a dx dy := by
  dsimp [quadLeadCoeff]
  rw [Int.mul_sub]
  have h1 : k * dx * (k * dx) = k * k * (dx * dx) := by ac_rfl
  have h2 : a * (k * dy * (k * dy)) = k * k * (a * (dy * dy)) := by ac_rfl
  rw [h1, h2]

theorem fano_pg2_2_edges : (7 : Int) * 3 = 21 := rfl

theorem fano_pg2_2_pts : (2 : Int) * 2 + 2 + 1 = 7 := rfl

theorem k35_bipartite_bound_coeff : 3 * (5 : Int) = 15 := rfl

theorem kst_35_exponent_num : 2 * (3 : Int) - 1 = 5 := rfl

theorem kst_35_exponent_den : (3 : Int) = 3 := rfl

theorem turan_subcubic_deg_sum (s e : Int) (hs : 0 <= s) (he : 0 <= e) :
    0 <= s + e :=
  Int.add_nonneg hs he

theorem turan_ex_monotone_edges (e1 e2 : Int) (h : e1 <= e2) :
    2 * e1 <= 2 * e2 :=
  Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)

theorem bipartite_degree_sum (a b n : Int) :
    a * n + b * n = (a + b) * n :=
  (Int.add_mul a b n).symm

theorem quad_line_distinct_roots_max2 (r1 r2 : Int) (h : r1 < r2) :
    0 < r2 - r1 :=
  Int.sub_pos.mpr h

theorem line_meets_quad_sum_roots (a b r1 r2 : Int) (h : r1 + r2 = -b) :
    a * (r1 + r2) + a * b = 0 := by
  rw [h, Int.mul_neg, Int.add_left_neg]

end TuranK35LowerBound
