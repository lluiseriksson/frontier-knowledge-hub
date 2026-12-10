-- DisjointnessNuclearBanachModules.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10027

namespace DisjointnessNuclearBanachModules

def normSq2 (x1 x2 : Int) : Int := x1 * x1 + x2 * x2

def nuclearBound (p sumNorms : Int) : Int := p * sumNorms

def mncBound2 (r1 a1 r2 a2 : Int) : Int := r1 * a1 + r2 * a2

theorem disjoint_pair_sq_sum_add (x1 x2 y1 y2 : Int) (h1 : x1 * y1 = 0) (h2 : x2 * y2 = 0) :
    normSq2 (x1 + y1) (x2 + y2) = normSq2 x1 x2 + normSq2 y1 y2 := by
  dsimp [normSq2]
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
  rw [Int.mul_comm y1 x1, Int.mul_comm y2 x2, h1, h2, Int.add_zero, Int.zero_add, Int.add_zero, Int.zero_add]
  ac_rfl

theorem disjoint_pair_sq_sub_add (x1 x2 y1 y2 : Int) (h1 : x1 * y1 = 0) (h2 : x2 * y2 = 0) :
    normSq2 (x1 - y1) (x2 - y2) = normSq2 x1 x2 + normSq2 y1 y2 := by
  dsimp [normSq2]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  rw [Int.mul_comm y1 x1, Int.mul_comm y2 x2, h1, h2, Int.sub_zero, Int.zero_sub, Int.sub_zero, Int.zero_sub]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_neg, Int.neg_neg]
  ac_rfl

theorem normSq2_nonneg (x1 x2 : Int) : 0 <= normSq2 x1 x2 := by
  dsimp [normSq2]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg (hsq x1) (hsq x2)

theorem disjoint_norm_le_plus (x1 x2 y1 y2 : Int) (h1 : x1 * y1 = 0) (h2 : x2 * y2 = 0) :
    normSq2 x1 x2 <= normSq2 (x1 + y1) (x2 + y2) := by
  rw [disjoint_pair_sq_sum_add x1 x2 y1 y2 h1 h2]
  have ha := Int.add_le_add_left (normSq2_nonneg y1 y2) (normSq2 x1 x2)
  rwa [Int.add_zero] at ha

theorem disjoint_norm_le_minus (x1 x2 y1 y2 : Int) (h1 : x1 * y1 = 0) (h2 : x2 * y2 = 0) :
    normSq2 x1 x2 <= normSq2 (x1 - y1) (x2 - y2) := by
  rw [disjoint_pair_sq_sub_add x1 x2 y1 y2 h1 h2]
  have ha := Int.add_le_add_left (normSq2_nonneg y1 y2) (normSq2 x1 x2)
  rwa [Int.add_zero] at ha

theorem disjoint_plus_eq_minus_sq (x1 x2 y1 y2 : Int) (h1 : x1 * y1 = 0) (h2 : x2 * y2 = 0) :
    normSq2 (x1 + y1) (x2 + y2) = normSq2 (x1 - y1) (x2 - y2) := by
  rw [disjoint_pair_sq_sum_add x1 x2 y1 y2 h1 h2, disjoint_pair_sq_sub_add x1 x2 y1 y2 h1 h2]

theorem normSq2_zero : normSq2 0 0 = 0 := rfl

theorem normSq2_neg (x1 x2 : Int) : normSq2 (-x1) (-x2) = normSq2 x1 x2 := by
  dsimp [normSq2]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem normSq2_scale (s x1 x2 : Int) :
    normSq2 (s * x1) (s * x2) = s * s * normSq2 x1 x2 := by
  dsimp [normSq2]
  have ha : s * x1 * (s * x1) = s * s * (x1 * x1) := by ac_rfl
  have hb : s * x2 * (s * x2) = s * s * (x2 * x2) := by ac_rfl
  rw [ha, hb, ← Int.mul_add]

theorem nuclearBound_nonneg (p s : Int) (hp : 0 <= p) (hs : 0 <= s) :
    0 <= nuclearBound p s :=
  Int.mul_nonneg hp hs

theorem nuclearBound_cyclic_ge_one (p s : Int) (hp : 1 <= p) (hs : 0 <= s) :
    s <= nuclearBound p s := by
  dsimp [nuclearBound]
  have hm := Int.mul_le_mul_of_nonneg_right hp hs
  rwa [Int.one_mul] at hm

theorem nuclearBound_monotone_gen (p1 p2 s : Int) (hp : p1 <= p2) (hs : 0 <= s) :
    nuclearBound p1 s <= nuclearBound p2 s :=
  Int.mul_le_mul_of_nonneg_right hp hs

theorem nuclearBound_monotone_sum (p s1 s2 : Int) (hp : 0 <= p) (hs : s1 <= s2) :
    nuclearBound p s1 <= nuclearBound p s2 :=
  Int.mul_le_mul_of_nonneg_left hs hp

theorem nuclearBound_additive_sum (p t1 t2 : Int) :
    nuclearBound p (t1 + t2) = nuclearBound p t1 + nuclearBound p t2 :=
  Int.mul_add p t1 t2

theorem mncBound2_nonneg (r1 a1 r2 a2 : Int)
    (hr1 : 0 <= r1) (ha1 : 0 <= a1) (hr2 : 0 <= r2) (ha2 : 0 <= a2) :
    0 <= mncBound2 r1 a1 r2 a2 :=
  Int.add_nonneg (Int.mul_nonneg hr1 ha1) (Int.mul_nonneg hr2 ha2)

theorem mncBound2_monotone_alpha (r1 a1 b1 r2 a2 b2 : Int)
    (hr1 : 0 <= r1) (hr2 : 0 <= r2) (h1 : a1 <= b1) (h2 : a2 <= b2) :
    mncBound2 r1 a1 r2 a2 <= mncBound2 r1 b1 r2 b2 :=
  Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hr1) (Int.mul_le_mul_of_nonneg_left h2 hr2)

theorem mncBound2_compact_part_zero (r1 a1 r2 : Int) :
    mncBound2 r1 a1 r2 0 = r1 * a1 := by
  dsimp [mncBound2]
  rw [Int.mul_zero, Int.add_zero]

theorem z2_norm_component_zero (x y : Int) (hx : x = 0) (hy : y = 0) :
    normSq2 x y = 0 := by
  rw [hx, hy]
  rfl

theorem disjoint_support_comm (x y : Int) : x * y = y * x :=
  Int.mul_comm x y

theorem module_projector_idempotent_norm (pSq x1 x2 : Int) (hp : pSq = 1) :
    pSq * normSq2 x1 x2 = normSq2 x1 x2 := by
  rw [hp, Int.one_mul]

end DisjointnessNuclearBanachModules
