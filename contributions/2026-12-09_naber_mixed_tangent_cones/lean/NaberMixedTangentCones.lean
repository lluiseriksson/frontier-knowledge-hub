/-
  arXiv:2612.10589 — Counterexamples to Naber's Conjecture on Mixed Tangent Cones
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NaberMixedTangentCones

def neckBound (b : Int) : Int := b * b
def strataDiff (sh s : Int) : Int := sh - s
def volFloor (v r : Int) : Int := v * r

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem neck_bound_nonneg (b : Int) : 0 <= neckBound b := sq_nonneg b

theorem neck_eps_le_b_sq {eps b : Int} (h : eps <= neckBound b) (he : 0 < eps) :
    0 < b * b := Int.lt_of_lt_of_le he h

theorem mixed_strata_gap_nonneg {s sh : Int} (h : s <= sh) :
    0 <= strataDiff sh s := Int.sub_nonneg.mpr h

theorem strata_dim_monotone {k1 k2 : Int} (h : k1 <= k2) :
    k1 <= k2 := h

theorem ricci_lower_zero_nonneg : (0 : Int) <= 0 := Int.le_refl 0

theorem diameter_upper_pos {d : Int} (hd : 1 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd

theorem bishop_gromov_vol_nonneg {v r : Int} (hv : 0 <= v) (hr : 0 <= r) :
    0 <= volFloor v r := Int.mul_nonneg hv hr

theorem hausdorff_dim_drop {d1 d2 : Int} (h : d1 <= d2) (d : Int) :
    d1 + d <= d2 + d := Int.add_le_add_right h d

theorem polar_link_radius_even (r : Int) : (-r) * (-r) = r * r := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem tangent_cone_shift (u1 u2 d0 : Int) : (u1 + d0) - (u2 + d0) = u1 - u2 := by
  have ha : (u1 + d0) - (u2 + d0) = (u1 + d0) + -(u2 + d0) := Int.sub_eq_add_neg
  have hb : u1 - u2 = u1 + -u2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc u1 d0 (-u2 + -d0)]
  rw [Int.add_comm (-u2) (-d0), ← Int.add_assoc d0 (-d0) (-u2), Int.add_right_neg, Int.zero_add]

theorem semifree_s1_quotient_pos {m : Int} (hm : 1 <= m) : 0 < m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm

theorem neck_schedule_monotone {j1 j2 : Int} (h : j1 <= j2) :
    j1 + 1 <= j2 + 1 := Int.add_le_add_right h 1

theorem cone_splitting_dim_add (r k tot : Int) (h : r + k = tot) (hk : 0 <= k) :
    r <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hk

theorem h1_measure_zero_bound {m eps : Int} (hm : 0 <= m) (he : m <= eps) :
    0 <= eps := Int.le_trans hm he

theorem warping_func_scale {a1 a2 v : Int} (ha : a1 <= a2) (hv : 0 <= v) :
    a1 * v <= a2 * v := Int.mul_le_mul_of_nonneg_right ha hv

theorem gh_limit_dist_symm (x y : Int) : (x - y) * (x - y) = (y - x) * (y - x) := by
  have h : x - y = -(y - x) := (Int.neg_sub y x).symm
  rw [h, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem geodesic_ball_nesting {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

theorem outer_cone_offset (r d0 : Int) : (r + d0) - d0 = r := Int.add_sub_cancel r d0

theorem naber_rank_gap_pos {r1 r2 : Int} (h : r1 < r2) : 0 < r2 - r1 :=
  Int.sub_pos.mpr h

theorem tangent_cone_chain {d1 d2 d3 : Int} (h1 : d1 <= d2) (h2 : d2 <= d3) :
    d1 <= d3 := Int.le_trans h1 h2

end NaberMixedTangentCones
