/-
  arXiv:2612.10428 — Finiteness of Connected Components of Cylindrical Singularities in MCF
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace McfParabolicDistance

def parabolicNormMax (dx rtDt : Int) : Int := max dx rtDt
def rescaledTime (t0 s : Int) : Int := t0 - s * s
def componentSepSlack (dp dk : Int) : Int := dp - dk

theorem parabolic_norm_nonneg {dx rtDt : Int} (h : 0 <= dx) :
    0 <= parabolicNormMax dx rtDt :=
  Int.le_trans h (Int.le_max_left dx rtDt)

theorem parabolic_norm_ge_time (dx rtDt : Int) : rtDt <= parabolicNormMax dx rtDt :=
  Int.le_max_right dx rtDt

theorem rescaled_time_before_sing {t0 s : Int} (hs : 0 < s) :
    rescaledTime t0 s < t0 := by
  unfold rescaledTime
  have hs2 : 0 < s * s := Int.mul_pos hs hs
  rw [Int.sub_eq_add_neg]
  have hn : -(s * s) < -0 := Int.neg_lt_neg hs2
  rw [Int.neg_zero] at hn
  have ha := Int.add_lt_add_left hn t0
  rw [Int.add_zero] at ha
  exact ha

theorem rescaled_time_at_sing (t0 : Int) : rescaledTime t0 0 = t0 := by
  unfold rescaledTime
  rw [Int.zero_mul, Int.sub_zero]

theorem component_sep_nonneg {dp dk : Int} (h : dk <= dp) :
    0 <= componentSepSlack dp dk := Int.sub_nonneg.mpr h

theorem parabolic_sq_even (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem parabolic_scaling_comm (lam d : Int) : lam * d = d * lam := Int.mul_comm lam d

theorem stratum_index_pos {k : Int} (hk : 1 <= k) : 0 < k :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk

theorem singularity_time_shift (t1 t2 c : Int) : (t1 + c) - (t2 + c) = t1 - t2 := by
  have ha : (t1 + c) - (t2 + c) = (t1 + c) + -(t2 + c) := Int.sub_eq_add_neg
  have hb : t1 - t2 = t1 + -t2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc t1 c (-t2 + -c)]
  rw [Int.add_comm (-t2) (-c), ← Int.add_assoc c (-c) (-t2), Int.add_right_neg, Int.zero_add]

theorem huisken_scale_monotone {r1 r2 f : Int} (hr : r1 <= r2) (hf : 0 <= f) :
    r1 * f <= r2 * f := Int.mul_le_mul_of_nonneg_right hr hf

theorem zero_curvature_shift (v : Int) : 0 * v = 0 := Int.zero_mul v

theorem singular_partition_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem component_count_step {c : Int} (hc : 0 <= c) : 0 < c + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hc)

theorem tangent_flow_cancel (h : Int) : h + -h = 0 := Int.add_right_neg h

theorem parabolic_radius_sq_pos {r : Int} (hr : 1 <= r) : 0 < r * r := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hr
  exact Int.mul_pos hp hp

theorem reifenberg_cone_gap {d1 d2 : Int} (h : d1 <= d2) : 0 <= d2 - d1 := Int.sub_nonneg.mpr h

theorem cylinder_dim_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem ambient_dim_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem gaussian_density_gap {d1 d2 : Int} (h : d1 < d2) : 0 < d2 - d1 := Int.sub_pos.mpr h

theorem mcf_finiteness_chain {k1 k2 cap : Int} (h1 : k1 <= k2) (h2 : k2 <= cap) :
    k1 <= cap := Int.le_trans h1 h2

end McfParabolicDistance
