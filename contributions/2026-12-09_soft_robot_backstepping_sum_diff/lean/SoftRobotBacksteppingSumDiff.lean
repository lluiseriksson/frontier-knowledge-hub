/-
  arXiv:2612.10801 — Articulated Soft-Robot Sum/Diff Motor Bijection & Backstepping Gains
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SoftRobotBacksteppingSumDiff

def thSum2 (t1 t2 : Int) : Int := t1 + t2

def thDiff2 (t1 t2 : Int) : Int := t1 - t2

def hCoupled (s1 s2 dq dThd : Int) : Int := s1 * (dq - dThd) + s2 * (dq + dThd)

def lGain (s1 s2 : Int) : Int := -(s1 + s2)

theorem thSum2_recover_t1 (t1 t2 : Int) : thSum2 t1 t2 + thDiff2 t1 t2 = 2 * t1 := by
  unfold thSum2 thDiff2
  rw [@Int.sub_eq_add_neg t1 t2, Int.add_comm t1 (-t2), <- Int.add_assoc (t1 + t2) (-t2) t1]
  rw [Int.add_assoc t1 t2 (-t2), Int.add_right_neg, Int.add_zero]
  exact (Int.two_mul t1).symm

theorem thDiff2_recover_t2 (t1 t2 : Int) : thSum2 t1 t2 - thDiff2 t1 t2 = 2 * t2 := by
  unfold thSum2 thDiff2
  rw [@Int.sub_eq_add_neg t1 t2, @Int.sub_eq_add_neg (t1 + t2) (t1 + -t2), @Int.neg_add t1 (-t2), Int.neg_neg]
  rw [Int.add_assoc t1 t2 (-t1 + t2), Int.add_comm t2 (-t1 + t2), Int.add_assoc (-t1) t2 t2]
  rw [Int.add_comm (-t1) (t2 + t2), <- Int.add_assoc t1 (t2 + t2) (-t1)]
  rw [Int.add_comm t1 (t2 + t2), Int.add_assoc (t2 + t2) t1 (-t1), Int.add_right_neg, Int.add_zero]
  exact (Int.two_mul t2).symm

theorem thSum2_diff2_sq_id (t1 t2 : Int) :
    thSum2 t1 t2 * thSum2 t1 t2 + thDiff2 t1 t2 * thDiff2 t1 t2 = 2 * (t1 * t1 + t2 * t2) := by
  unfold thSum2 thDiff2
  have ha : (t1 + t2) * (t1 + t2) = (t1 * t1 + t2 * t2) + 2 * (t1 * t2) := by
    rw [Int.add_mul t1 t2 (t1 + t2), Int.mul_add t1 t1 t2, Int.mul_add t2 t1 t2, Int.mul_comm t2 t1]
    rw [Int.add_assoc (t1 * t1) (t1 * t2) (t1 * t2 + t2 * t2), <- Int.add_assoc (t1 * t2) (t1 * t2) (t2 * t2)]
    rw [<- Int.two_mul (t1 * t2), Int.add_comm (2 * (t1 * t2)) (t2 * t2), <- Int.add_assoc (t1 * t1) (t2 * t2) (2 * (t1 * t2))]
  have hs : (t1 - t2) * (t1 - t2) = (t1 * t1 + t2 * t2) - 2 * (t1 * t2) := by
    rw [Int.sub_mul t1 t2 (t1 - t2), Int.mul_sub t1 t1 t2, Int.mul_sub t2 t1 t2, Int.mul_comm t2 t1]
    rw [@Int.sub_eq_add_neg (t1 * t1) (t1 * t2), @Int.sub_eq_add_neg (t1 * t2) (t2 * t2)]
    rw [@Int.sub_eq_add_neg (_ + -_) (_ + -_), @Int.neg_add _ (-(t2 * t2)), Int.neg_neg]
    rw [Int.add_assoc (t1 * t1) (-(t1 * t2)) (-(t1 * t2) + t2 * t2)]
    rw [<- Int.add_assoc (-(t1 * t2)) (-(t1 * t2)) (t2 * t2), Int.add_comm (-(t1 * t2) + -(t1 * t2)) (t2 * t2)]
    rw [<- Int.add_assoc (t1 * t1) (t2 * t2) (-(t1 * t2) + -(t1 * t2))]
    rw [<- @Int.neg_add (t1 * t2) (t1 * t2), <- Int.two_mul (t1 * t2), <- @Int.sub_eq_add_neg (t1 * t1 + t2 * t2) (2 * (t1 * t2))]
  rw [ha, hs, @Int.sub_eq_add_neg (t1 * t1 + t2 * t2) (2 * (t1 * t2))]
  rw [Int.add_assoc (t1 * t1 + t2 * t2) (2 * (t1 * t2)) ((t1 * t1 + t2 * t2) + -(2 * (t1 * t2)))]
  rw [Int.add_comm (t1 * t1 + t2 * t2) (-(2 * (t1 * t2)))]
  rw [<- Int.add_assoc (2 * (t1 * t2)) (-(2 * (t1 * t2))) (t1 * t1 + t2 * t2), Int.add_right_neg, Int.zero_add]
  exact (Int.two_mul (t1 * t1 + t2 * t2)).symm

theorem thSum2_comm (t1 t2 : Int) : thSum2 t1 t2 = thSum2 t2 t1 := Int.add_comm t1 t2

theorem thDiff2_skew (t1 t2 : Int) : thDiff2 t2 t1 = -thDiff2 t1 t2 := by
  unfold thDiff2
  rw [@Int.sub_eq_add_neg t2 t1, @Int.sub_eq_add_neg t1 t2, @Int.neg_add t1 (-t2), Int.neg_neg, Int.add_comm (-t1) t2]

theorem thDiff2_diag (t : Int) : thDiff2 t t = 0 := Int.sub_self t

theorem hCoupled_reorg (s1 s2 dq dThd : Int) :
    hCoupled s1 s2 dq dThd = (s1 + s2) * dq - (s1 - s2) * dThd := by
  unfold hCoupled
  rw [Int.mul_sub s1 dq dThd, Int.mul_add s2 dq dThd]
  rw [@Int.sub_eq_add_neg (s1 * dq) (s1 * dThd), Int.add_assoc (s1 * dq) (-(s1 * dThd)) (s2 * dq + s2 * dThd)]
  rw [Int.add_comm (-(s1 * dThd)) (s2 * dq + s2 * dThd), Int.add_assoc (s2 * dq) (s2 * dThd) (-(s1 * dThd))]
  rw [<- Int.add_assoc (s1 * dq) (s2 * dq) (s2 * dThd + -(s1 * dThd)), <- Int.add_mul s1 s2 dq]
  rw [<- @Int.sub_eq_add_neg (s2 * dThd) (s1 * dThd)]
  rw [<- @Int.neg_sub (s1 * dThd) (s2 * dThd), <- Int.sub_mul s1 s2 dThd]
  rw [<- @Int.sub_eq_add_neg ((s1 + s2) * dq) ((s1 - s2) * dThd)]

theorem hCoupled_balanced_symm (s dq dThd : Int) : hCoupled s s dq dThd = (s + s) * dq := by
  rw [hCoupled_reorg, Int.sub_self, Int.zero_mul, Int.sub_zero]

theorem hCoupled_zero_vel (s1 s2 dThd : Int) : hCoupled s1 s2 0 dThd = (s2 - s1) * dThd := by
  rw [hCoupled_reorg, Int.mul_zero, Int.zero_sub, <- Int.neg_mul]
  have hn : -(s1 - s2) = s2 - s1 := by
    rw [@Int.sub_eq_add_neg s1 s2, @Int.neg_add s1 (-s2), Int.neg_neg, Int.add_comm (-s1) s2, <- @Int.sub_eq_add_neg s2 s1]
  rw [hn]

theorem hCoupled_pure_sync (s1 s2 dq : Int) : hCoupled s1 s2 dq 0 = (s1 + s2) * dq := by
  rw [hCoupled_reorg, Int.mul_zero, Int.sub_zero]

theorem hCoupled_scale_s (k s1 s2 dq dThd : Int) :
    hCoupled (k * s1) (k * s2) dq dThd = k * hCoupled s1 s2 dq dThd := by
  unfold hCoupled
  rw [Int.mul_assoc k s1 (dq - dThd), Int.mul_assoc k s2 (dq + dThd), <- Int.mul_add k]

theorem lGain_nonpos {s1 s2 : Int} (h1 : 0 <= s1) (h2 : 0 <= s2) : lGain s1 s2 <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.add_nonneg h1 h2)

theorem lGain_neg {s1 s2 : Int} (h1 : 0 < s1) (h2 : 0 < s2) : lGain s1 s2 < 0 := by
  unfold lGain
  have hp := Int.add_lt_add h1 h2
  rw [Int.add_zero] at hp
  have h := Int.add_lt_add_left hp (-(s1 + s2))
  rw [Int.add_zero, Int.add_left_neg] at h
  exact h

theorem lGain_comm (s1 s2 : Int) : lGain s1 s2 = lGain s2 s1 := by
  unfold lGain
  rw [Int.add_comm s1 s2]

theorem lGain_anti {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    lGain a2 b2 <= lGain a1 b1 :=
  Int.neg_le_neg (Int.add_le_add ha hb)

theorem lGain_scale (k s1 s2 : Int) : lGain (k * s1) (k * s2) = k * lGain s1 s2 := by
  unfold lGain
  rw [<- Int.mul_add k s1 s2, Int.mul_neg]

theorem hCoupled_lGain_neg_id (s1 s2 : Int) : -(s1 + s2) = lGain s1 s2 := rfl

theorem elasticForce_odd (k1 k3 phi : Int) :
    k1 * (-phi) + k3 * ((-phi) * (-phi) * (-phi)) = -(k1 * phi + k3 * (phi * phi * phi)) := by
  rw [Int.neg_mul_neg, Int.mul_neg k1 phi, Int.mul_neg (phi * phi) phi, Int.mul_neg k3 (phi * phi * phi)]
  rw [<- @Int.neg_add (k1 * phi) (k3 * (phi * phi * phi))]

theorem elasticPower_nonneg {k1 phi : Int} (hk : 0 <= k1) : 0 <= phi * (k1 * phi) := by
  rw [<- Int.mul_assoc phi k1 phi, Int.mul_comm phi k1, Int.mul_assoc k1 phi phi]
  have sq : 0 <= phi * phi := by
    match Int.le_total 0 phi with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -phi := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.mul_nonneg hk sq

theorem thSum2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    thSum2 a1 b1 <= thSum2 a2 b2 := Int.add_le_add ha hb

end SoftRobotBacksteppingSumDiff
