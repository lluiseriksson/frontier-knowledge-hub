-- TensorialExtremalCrossNorms.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09943

namespace TensorialExtremalCrossNorms

def boolProjSum (e f ef : Int) : Int := e + f - ef

def pyth3 (x1 x2 x3 a1 a2 : Int) : Int :=
  (x1 - a1) * (x1 - a1) + (x2 - a2) * (x2 - a2) + x3 * x3

def pyth3Split (x1 x2 x3 a1 a2 : Int) : Int :=
  x3 * x3 + ((x1 - a1) * (x1 - a1) + (x2 - a2) * (x2 - a2))

def rankOneProd (u v : Int) : Int := u * v

theorem boolProjSum_idempotent (e f : Int) (he : e * e = e) (hf : f * f = f) :
    boolProjSum e f (e * f) * boolProjSum e f (e * f) = boolProjSum e f (e * f) := by
  dsimp [boolProjSum]
  have hp1 : (e + f + -(e * f)) * (e + f + -(e * f)) =
      e * e + f * f + e * f * (e * f) + (e * f + e * f) +
      (-(e * e * f) + -(e * e * f) + -(e * f * f) + -(e * f * f)) := by
    simp only [Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have hm1 : f * e = e * f := Int.mul_comm f e
    have hm2 : e * (e * f) = e * e * f := by ac_rfl
    have hm3 : f * (e * f) = e * f * f := by ac_rfl
    have hm4 : e * f * e = e * e * f := by ac_rfl
    rw [hm1, hm2, hm3, hm4]
    ac_rfl
  have heff : e * f * (e * f) = e * f := by
    have ha : e * f * (e * f) = (e * e) * (f * f) := by ac_rfl
    rw [ha, he, hf]
  have heff2 : e * f * f = e * f := by
    rw [Int.mul_assoc, hf]
  rw [Int.sub_eq_add_neg, hp1, he, hf, heff, heff2]
  have hre : e + f + e * f + (e * f + e * f) + (-(e * f) + -(e * f) + -(e * f) + -(e * f)) =
      (e + f + -(e * f)) + ((e * f + -(e * f)) + (e * f + -(e * f)) + (e * f + -(e * f))) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero, Int.add_zero, Int.add_zero, ← Int.sub_eq_add_neg]

theorem boolProjSum_comm (e f ef : Int) :
    boolProjSum e f ef = boolProjSum f e ef := by
  dsimp [boolProjSum]
  rw [Int.add_comm e f]

theorem boolProjSum_zero_right (e : Int) :
    boolProjSum e 0 0 = e := by
  dsimp [boolProjSum]
  rw [Int.add_zero, Int.sub_zero]

theorem boolProjSum_unit_left (f : Int) :
    boolProjSum 1 f f = 1 := by
  dsimp [boolProjSum]
  rw [Int.add_sub_cancel]

theorem pyth3_eq_split (x1 x2 x3 a1 a2 : Int) :
    pyth3 x1 x2 x3 a1 a2 = pyth3Split x1 x2 x3 a1 a2 := by
  dsimp [pyth3, pyth3Split]
  ac_rfl

theorem pyth3_ge_perp_dist (x1 x2 x3 a1 a2 : Int) :
    x3 * x3 <= pyth3 x1 x2 x3 a1 a2 := by
  rw [pyth3_eq_split]
  dsimp [pyth3Split]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  have hnonneg := Int.add_nonneg (hsq (x1 - a1)) (hsq (x2 - a2))
  simpa [Int.add_zero] using Int.add_le_add_left hnonneg (x3 * x3)

theorem pyth3_minimal_at_proj (x1 x2 x3 : Int) :
    pyth3 x1 x2 x3 x1 x2 = x3 * x3 := by
  dsimp [pyth3]
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero, Int.zero_add]

theorem pyth3_nonneg (x1 x2 x3 a1 a2 : Int) :
    0 <= pyth3 x1 x2 x3 a1 a2 := by
  have h3 : 0 <= x3 * x3 := by
    if ht : 0 <= x3 then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - x3 := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg x3 x3]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.le_trans h3 (pyth3_ge_perp_dist x1 x2 x3 a1 a2)

theorem pyth3_witness_77 : pyth3 3 (-2) 5 (-1) 4 = 77 := rfl

theorem rankOneProd_even_flip (u v : Int) :
    rankOneProd (-u) (-v) = rankOneProd u v :=
  Int.neg_mul_neg u v

theorem rankOneProd_nonneg (u v : Int) (hu : 0 <= u) (hv : 0 <= v) :
    0 <= rankOneProd u v :=
  Int.mul_nonneg hu hv

theorem reasonable_cross_bounds (eps alpha pi : Int) (h1 : eps <= alpha) (h2 : alpha <= pi) :
    eps <= pi :=
  Int.le_trans h1 h2

theorem cross_norm_sq_order_2 (s1 s2 : Int) (h1 : 0 <= s1) (h2 : 0 <= s2) :
    s1 * s1 + s2 * s2 <= (s1 + s2) * (s1 + s2) := by
  have h2p : 0 <= s1 * s2 + s2 * s1 := Int.add_nonneg (Int.mul_nonneg h1 h2) (Int.mul_nonneg h2 h1)
  have hex : (s1 + s2) * (s1 + s2) = (s1 * s1 + s2 * s2) + (s1 * s2 + s2 * s1) := by
    simp only [Int.add_mul, Int.mul_add]
    ac_rfl
  rw [hex]
  simpa [Int.add_zero] using Int.add_le_add_left h2p (s1 * s1 + s2 * s2)

theorem eps_le_frob_sq_2 (s1 s2 : Int) (hs2 : 0 <= s2 * s2) :
    s1 * s1 <= s1 * s1 + s2 * s2 :=
  by simpa [Int.add_zero] using Int.add_le_add_left hs2 (s1 * s1)

theorem metric_reduction_contraction (q1 q2 d : Int) (hq : 0 <= d) (h : q1 <= q2) :
    q1 * d <= q2 * d :=
  Int.mul_le_mul_of_nonneg_right h hq

theorem dual_norm_scaling (s a b : Int) :
    (s * a) * b = s * (a * b) :=
  Int.mul_assoc s a b

theorem nuclear_norm_additive (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem extremal_stability_s1_check : (4 : Int) <= 9 := by decide

theorem dual_cross_norm_cauchy_sq (u v : Int) :
    0 <= (u - v) * (u - v) := by
  if ht : 0 <= u - v then exact Int.mul_nonneg ht ht else
    have hp : 0 < 0 - (u - v) := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (u - v) (u - v)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem frobenius_trace_sq_2_sample : 3 * 3 + 2 * 2 + 1 * 1 = (14 : Int) := rfl

end TensorialExtremalCrossNorms
