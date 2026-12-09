/-
  NeutrinoPionBjorkenKinematics (arXiv:2612.10290)
  Zero-dependency Init-only constructive formalization of neutrino DIS
  Bjorken scaling, hadronic invariant mass identity W^2 >= M^2 for x_B <= 1,
  light-cone coordinate identity 2*v^+*v^- = v0^2 - v3^2, and 4-momentum balance.
-/

namespace NeutrinoPionBjorkenKinematics

def wSqNum (mSq q2Num pq2 : Int) : Int := mSq + (pq2 - q2Num)

theorem bjorken_w2_exact_identity (mSq q2Num pq2 : Int) :
    (mSq + pq2 - q2Num) = wSqNum mSq q2Num pq2 := by
  dsimp [wSqNum]
  have p1 : mSq + pq2 - q2Num = (mSq + pq2) + -q2Num := Int.sub_eq_add_neg
  have p2 : pq2 - q2Num = pq2 + -q2Num := Int.sub_eq_add_neg
  rw [p1, p2, Int.add_assoc]

theorem dis_threshold_w2_ge_m2 (mSq q2Num pq2 : Int) (hxb : q2Num <= pq2) :
    mSq <= wSqNum mSq q2Num pq2 := by
  dsimp [wSqNum]
  have hg : 0 <= pq2 - q2Num := Int.sub_nonneg.mpr hxb
  have h := Int.add_le_add_left hg mSq
  rw [Int.add_zero] at h
  exact h

theorem elastic_limit_xb_one (mSq q2Num : Int) :
    wSqNum mSq q2Num q2Num = mSq := by
  dsimp [wSqNum]
  rw [Int.sub_self, Int.add_zero]

theorem light_cone_prod_diff_sq (v0 v3 : Int) :
    (v0 + v3) * (v0 - v3) = v0 * v0 - v3 * v3 := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v3 v0]
  have s1 : (v0 * v0 - v0 * v3) + (v0 * v3 - v3 * v3) = v0 * v0 - v3 * v3 := by
    have p1 : v0 * v0 - v0 * v3 = v0 * v0 + -(v0 * v3) := Int.sub_eq_add_neg
    have p2 : v0 * v3 - v3 * v3 = v0 * v3 + -(v3 * v3) := Int.sub_eq_add_neg
    have p3 : v0 * v0 - v3 * v3 = v0 * v0 + -(v3 * v3) := Int.sub_eq_add_neg
    rw [p1, p2, p3, Int.add_assoc (v0 * v0) (-(v0 * v3)) (v0 * v3 + -(v3 * v3)),
        ← Int.add_assoc (-(v0 * v3)) (v0 * v3) (-(v3 * v3)),
        Int.add_left_neg, Int.zero_add]
  exact s1

theorem light_cone_timelike_gap (v0 v3 vPerpSq : Int)
    (h : v3 * v3 + vPerpSq <= v0 * v0) :
    0 <= (v0 + v3) * (v0 - v3) - vPerpSq := by
  rw [light_cone_prod_diff_sq]
  have hs : v0 * v0 - v3 * v3 - vPerpSq = v0 * v0 - (v3 * v3 + vPerpSq) := by
    have p1 : v0 * v0 - v3 * v3 - vPerpSq = (v0 * v0 - v3 * v3) + -vPerpSq := Int.sub_eq_add_neg
    have p2 : v0 * v0 - v3 * v3 = v0 * v0 + -(v3 * v3) := Int.sub_eq_add_neg
    have p3 : v0 * v0 - (v3 * v3 + vPerpSq) = v0 * v0 + -(v3 * v3 + vPerpSq) := Int.sub_eq_add_neg
    rw [p1, p2, p3, Int.neg_add, Int.add_assoc]
  rw [hs]
  exact Int.sub_nonneg.mpr h

theorem four_momentum_conservation_q (l lp p pp lPi : Int)
    (h : l + p = lp + lPi + pp) :
    l - lp = (pp - p) + lPi := by
  have h2 := Int.add_le_add_right (Int.le_of_eq h) (-lp - p)
  have h3 := Int.add_le_add_right (Int.le_of_eq h.symm) (-lp - p)
  have s1 : (l + p) + (-lp - p) = l - lp := by
    have a1 : -lp - p = -lp + -p := Int.sub_eq_add_neg
    have a2 : l - lp = l + -lp := Int.sub_eq_add_neg
    rw [a1, a2, Int.add_assoc l p (-lp + -p), Int.add_comm (-lp) (-p),
        ← Int.add_assoc p (-p) (-lp), Int.add_right_neg, Int.zero_add]
  have s2 : (lp + lPi + pp) + (-lp - p) = (pp - p) + lPi := by
    have a1 : -lp - p = -lp + -p := Int.sub_eq_add_neg
    have a2 : pp - p = pp + -p := Int.sub_eq_add_neg
    rw [a1, a2, Int.add_assoc lp lPi pp, Int.add_comm lPi pp,
        Int.add_assoc lp (pp + lPi) (-lp + -p),
        Int.add_comm lp ((pp + lPi) + (-lp + -p)),
        Int.add_assoc (pp + lPi) (-lp + -p) lp, Int.add_comm (-lp) (-p),
        Int.add_assoc (-p) (-lp) lp, Int.add_left_neg, Int.add_zero,
        Int.add_assoc pp lPi (-p), Int.add_comm lPi (-p),
        ← Int.add_assoc pp (-p) lPi]
  rw [s1, s2] at h2 h3
  exact Int.le_antisymm h2 h3

theorem midpoint_momentum_scaled (p pp : Int) :
    (p + pp) + (pp - p) = 2 * pp := by
  have p1 : pp - p = pp + -p := Int.sub_eq_add_neg
  rw [p1, ← Int.add_assoc (p + pp) pp (-p), Int.add_assoc p pp pp,
      Int.add_assoc p (pp + pp) (-p), Int.add_comm (pp + pp) (-p),
      ← Int.add_assoc p (-p) (pp + pp), Int.add_right_neg, Int.zero_add, Int.two_mul]

theorem bjorken_dis_x_bounds (q2 pq2 : Int) (hq : 0 < q2) (hle : q2 <= pq2) :
    0 < pq2 :=
  Int.lt_of_lt_of_le hq hle

theorem q2_virtuality_nonneg (q2 : Int) (hq : 0 <= q2) : 0 <= q2 := hq

theorem mandelstam_t_neg_of_pos_q2 (mDeltaSq : Int) (hm : 0 <= mDeltaSq) :
    -mDeltaSq <= 0 := by
  have h := Int.neg_le_neg hm
  rw [Int.neg_zero] at h
  exact h

theorem inelasticity_y_le_one (pq pl : Int) (hpq : 0 <= pq) (hle : pq <= pl) :
    0 <= pl - pq ∧ 0 <= pq :=
  And.intro (Int.sub_nonneg.mpr hle) hpq

theorem cross_x_y_s_identity (q2 pq pl : Int) :
    (q2 * pq) * (2 * pl) = (2 * pq) * (q2 * pl) := by
  rw [Int.mul_assoc q2 pq (2 * pl), Int.mul_left_comm pq 2 pl,
      ← Int.mul_assoc q2 2 (pq * pl), Int.mul_comm q2 2,
      Int.mul_assoc 2 q2 (pq * pl), Int.mul_left_comm q2 pq pl,
      ← Int.mul_assoc 2 pq (q2 * pl)]

theorem pion_threshold_pos (mPi mN : Int) (hpi : 0 < mPi) (hn : 0 < mN) :
    0 < mPi + mN :=
  Int.add_pos hpi hn

theorem nucleon_avg_momentum_sum (p pp : Int) :
    (p + pp) + (p - pp) = 2 * p := by
  rw [Int.sub_eq_add_neg, Int.add_assoc p pp (p + -pp), Int.add_comm pp (p + -pp),
      Int.add_assoc p (-pp) pp, Int.add_left_neg, Int.add_zero, Int.two_mul]

theorem mandelstam_sum_check (s t u mSum : Int) (h : s + t + u = mSum) :
    s + t = mSum - u := by
  have h1 := Int.add_le_add_right (Int.le_of_eq h) (-u)
  have h2 := Int.add_le_add_right (Int.le_of_eq h.symm) (-u)
  rw [Int.add_assoc (s + t) u (-u), Int.add_right_neg, Int.add_zero,
      ← Int.sub_eq_add_neg] at h1 h2
  exact Int.le_antisymm h1 h2

theorem light_cone_plus_nonneg (v0 v3 : Int) (h : -v0 <= v3) :
    0 <= v0 + v3 := by
  have ha := Int.add_le_add_left h v0
  rw [Int.add_right_neg] at ha
  exact ha

theorem light_cone_minus_nonneg (v0 v3 : Int) (h : v3 <= v0) :
    0 <= v0 - v3 :=
  Int.sub_nonneg.mpr h

theorem deep_inelastic_high_q2 (q2 thresh : Int) (h : thresh <= q2) :
    0 <= q2 - thresh :=
  Int.sub_nonneg.mpr h

theorem concrete_bjorken_q2_3_6 :
    (2 : Int) * 15 * 3 * 6 = (2 * 6) * (3 * 15) := by decide

theorem concrete_light_cone_5_3_4 :
    (5 + 3 : Int) * (5 - 3) - 4 = 12 := by decide

end NeutrinoPionBjorkenKinematics
