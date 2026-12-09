/-
  arXiv:2612.10857 — Proximal Actor-Critic Pinsker Trajectory & Value Trust-Region Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ProximalActorCriticPinsker

def klStep (k1 k2 : Int) : Int := k1 + k2

def pinskerGap (kl vDiff : Int) : Int := kl - 2 * (vDiff * vDiff)

def valDiff (vNew vOld : Int) : Int := vNew - vOld

def critLoss (l1 l2 : Int) : Int := l1 + l2

theorem pac_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem valDiff_self (v : Int) : valDiff v v = 0 := Int.sub_self v

theorem valDiff_skew (a b : Int) : valDiff a b = -valDiff b a := by
  unfold valDiff
  rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg b a, @Int.neg_add b (-a), Int.neg_neg, Int.add_comm (-b) a]

theorem valDiff_triangle (a b c : Int) : valDiff c a = valDiff c b + valDiff b a := by
  unfold valDiff
  rw [@Int.sub_eq_add_neg c a, @Int.sub_eq_add_neg c b, @Int.sub_eq_add_neg b a]
  rw [Int.add_assoc c (-b) (b + -a), <- Int.add_assoc (-b) b (-a), Int.add_left_neg, Int.zero_add]

theorem valDiff_sq_symm (a b : Int) : valDiff a b * valDiff a b = valDiff b a * valDiff b a := by
  rw [valDiff_skew a b, Int.neg_mul_neg]

theorem klStep_nonneg {k1 k2 : Int} (h1 : 0 <= k1) (h2 : 0 <= k2) : 0 <= klStep k1 k2 :=
  Int.add_nonneg h1 h2

theorem klStep_comm (k1 k2 : Int) : klStep k1 k2 = klStep k2 k1 := Int.add_comm k1 k2

theorem klStep_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    klStep a1 b1 <= klStep a2 b2 := Int.add_le_add ha hb

theorem pinskerGap_nonneg_of_le {kl vDiff : Int} (h : 2 * (vDiff * vDiff) <= kl) :
    0 <= pinskerGap kl vDiff := Int.sub_nonneg_of_le h

theorem pinskerGap_le_of_nonneg {kl vDiff : Int} (h : 0 <= pinskerGap kl vDiff) :
    2 * (vDiff * vDiff) <= kl := Int.le_of_sub_nonneg h

theorem pinskerGap_zero_diff (kl : Int) : pinskerGap kl 0 = kl := by
  unfold pinskerGap
  rw [Int.mul_zero, Int.mul_zero, Int.sub_zero]

theorem pinskerGap_even (kl v : Int) : pinskerGap kl (-v) = pinskerGap kl v := by
  unfold pinskerGap
  rw [Int.neg_mul_neg]

theorem pinskerGap_mono_kl {kl1 kl2 v : Int} (h : kl1 <= kl2) :
    pinskerGap kl1 v <= pinskerGap kl2 v :=
  Int.sub_le_sub_right h (2 * (v * v))

theorem pinskerGap_chain {k1 k2 d1 d2 : Int} (h1 : 0 <= pinskerGap k1 d1) (h2 : 0 <= pinskerGap k2 d2) :
    2 * (d1 * d1 + d2 * d2) <= klStep k1 k2 := by
  rw [Int.mul_add 2 (d1 * d1) (d2 * d2)]
  exact Int.add_le_add (pinskerGap_le_of_nonneg h1) (pinskerGap_le_of_nonneg h2)

theorem am_gm_sum_sq (d1 d2 : Int) : (d1 + d2) * (d1 + d2) <= 2 * (d1 * d1 + d2 * d2) := by
  apply Int.le_of_sub_nonneg
  have hid : 2 * (d1 * d1 + d2 * d2) - (d1 + d2) * (d1 + d2) = (d1 - d2) * (d1 - d2) := by
    rw [Int.mul_add 2 (d1 * d1) (d2 * d2), Int.two_mul (d1 * d1), Int.two_mul (d2 * d2)]
    rw [Int.add_mul d1 d2 (d1 + d2), Int.mul_add d1 d1 d2, Int.mul_add d2 d1 d2, Int.mul_comm d2 d1]
    rw [Int.sub_mul d1 d2 (d1 - d2), Int.mul_sub d1 d1 d2, Int.mul_sub d2 d1 d2, Int.mul_comm d2 d1]
    rw [@Int.sub_eq_add_neg (d1 * d1) (d1 * d2), @Int.sub_eq_add_neg (d1 * d2) (d2 * d2)]
    rw [@Int.sub_eq_add_neg (_ + -_) (_ + -_), @Int.neg_add _ (-(d2 * d2)), Int.neg_neg]
    rw [Int.add_assoc (d1 * d1) (-(d1 * d2)) (-(d1 * d2) + d2 * d2)]
    rw [<- Int.add_assoc (-(d1 * d2)) (-(d1 * d2)) (d2 * d2)]
    rw [Int.add_comm (-(d1 * d2) + -(d1 * d2)) (d2 * d2)]
    rw [<- Int.add_assoc (d1 * d1) (d2 * d2) (-(d1 * d2) + -(d1 * d2))]
    rw [<- @Int.neg_add (d1 * d2) (d1 * d2)]
    have hk2 : forall x y z : Int, (x + x + (y + y)) - ((x + z) + (z + y)) = (x + y) + -(z + z) := by
      intro x y z
      rw [@Int.sub_eq_add_neg (x + x + (y + y)) ((x + z) + (z + y)), @Int.neg_add (x + z) (z + y)]
      rw [@Int.neg_add x z, @Int.neg_add z y]
      rw [<- Int.add_assoc (x + x) y y, Int.add_assoc x x y, Int.add_comm x (x + y), Int.add_assoc (x + y) x y]
      rw [Int.add_assoc (-x) (-z) (-z + -y), <- Int.add_assoc (-z) (-z) (-y)]
      rw [Int.add_comm (-z + -z) (-y), <- Int.add_assoc (-x) (-y) (-z + -z)]
      rw [<- @Int.neg_add x y, <- Int.add_assoc ((x + y) + (x + y)) (-(x + y)) (-z + -z)]
      rw [Int.add_assoc (x + y) (x + y) (-(x + y)), Int.add_right_neg, Int.add_zero]
      rw [<- @Int.neg_add z z]
    exact hk2 (d1 * d1) (d2 * d2) (d1 * d2)
  rw [hid]
  exact pac_sq_nonneg (d1 - d2)

theorem two_step_pinsker_bound {k1 k2 v0 v1 v2 : Int}
    (h1 : 0 <= pinskerGap k1 (valDiff v1 v0))
    (h2 : 0 <= pinskerGap k2 (valDiff v2 v1)) :
    valDiff v2 v0 * valDiff v2 v0 <= klStep k1 k2 := by
  rw [valDiff_triangle v0 v1 v2, Int.add_comm (valDiff v2 v1) (valDiff v1 v0)]
  exact Int.le_trans (am_gm_sum_sq (valDiff v1 v0) (valDiff v2 v1)) (pinskerGap_chain h1 h2)

theorem critLoss_nonneg {l1 l2 : Int} (h1 : 0 <= l1) (h2 : 0 <= l2) : 0 <= critLoss l1 l2 :=
  Int.add_nonneg h1 h2

theorem critLoss_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    critLoss a1 b1 <= critLoss a2 b2 := Int.add_le_add ha hb

theorem klStep_zero_left (k2 : Int) : klStep 0 k2 = k2 := Int.zero_add k2

theorem pinskerGap_scale (k kl v : Int) :
    pinskerGap (k * k * kl) (k * v) = k * k * pinskerGap kl v := by
  unfold pinskerGap
  have hf : 2 * ((k * v) * (k * v)) = k * k * (2 * (v * v)) := by
    rw [Int.mul_assoc k v (k * v), Int.mul_comm v (k * v), Int.mul_assoc k v v, <- Int.mul_assoc k k (v * v)]
    rw [<- Int.mul_assoc 2 (k * k) (v * v), Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 (v * v)]
  rw [hf, <- Int.mul_sub (k * k) kl (2 * (v * v))]

end ProximalActorCriticPinsker
