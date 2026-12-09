/-
  arXiv:2612.10788 — Bound-State Continuum Waveguide Dimer Hopping & Damping Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BicWaveguideDimerHopping

def oddIdx (k : Int) : Int := 2 * k - 1

def evenIdx (k : Int) : Int := 2 * k

def dimerMargin (k : Int) : Int := evenIdx k - oddIdx k

def lossDecay (alpha ampSq : Int) : Int := -(2 * alpha * ampSq)

theorem dimerMargin_one (k : Int) : dimerMargin k = 1 := by
  unfold dimerMargin evenIdx oddIdx
  rw [@Int.sub_eq_add_neg (2 * k) 1, @Int.sub_eq_add_neg (2 * k) (2 * k + -1), @Int.neg_add (2 * k) (-1)]
  rw [Int.neg_neg, <- Int.add_assoc (2 * k) (-(2 * k)) 1, Int.add_right_neg, Int.zero_add]

theorem oddIdx_lt_evenIdx (k : Int) : oddIdx k < evenIdx k := by
  have h := dimerMargin_one k
  unfold dimerMargin at h
  exact Int.sub_pos.mp (by rw [h]; decide)

theorem oddIdx_pos {k : Int} (hk : 1 <= k) : 0 < oddIdx k := by
  unfold oddIdx
  have h2 := Int.mul_le_mul_of_nonneg_left hk (by decide : (0 : Int) <= 2)
  rw [Int.mul_one] at h2
  have hs := Int.sub_le_sub_right h2 1
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 2 - 1) hs

theorem evenIdx_pos {k : Int} (hk : 1 <= k) : 0 < evenIdx k :=
  Int.lt_trans (oddIdx_pos hk) (oddIdx_lt_evenIdx k)

theorem oddIdx_mono {k1 k2 : Int} (hk : k1 <= k2) : oddIdx k1 <= oddIdx k2 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hk (by decide : (0 : Int) <= 2)) 1

theorem evenIdx_mono {k1 k2 : Int} (hk : k1 <= k2) : evenIdx k1 <= evenIdx k2 :=
  Int.mul_le_mul_of_nonneg_left hk (by decide : (0 : Int) <= 2)

theorem dimer_ratio_cross_mono {k1 k2 : Int} (_h1 : 1 <= k1) (hk : k1 <= k2) :
    evenIdx k2 * oddIdx k1 <= evenIdx k1 * oddIdx k2 := by
  unfold evenIdx oddIdx
  apply Int.le_of_sub_nonneg
  have hid : (2 * k1) * (2 * k2 - 1) - (2 * k2) * (2 * k1 - 1) = 2 * (k2 - k1) := by
    rw [Int.mul_sub (2 * k1) (2 * k2) 1, Int.mul_one, Int.mul_sub (2 * k2) (2 * k1) 1, Int.mul_one]
    rw [Int.mul_comm (2 * k2) (2 * k1)]
    rw [@Int.sub_eq_add_neg (2 * k1 * (2 * k2)) (2 * k1), @Int.sub_eq_add_neg (2 * k1 * (2 * k2)) (2 * k2)]
    rw [@Int.sub_eq_add_neg (2 * k1 * (2 * k2) + -(2 * k1)) (2 * k1 * (2 * k2) + -(2 * k2))]
    rw [@Int.neg_add (2 * k1 * (2 * k2)) (-(2 * k2)), Int.neg_neg]
    rw [Int.add_assoc (2 * k1 * (2 * k2)) (-(2 * k1)) (-(2 * k1 * (2 * k2)) + 2 * k2)]
    rw [Int.add_comm (-(2 * k1)) (-(2 * k1 * (2 * k2)) + 2 * k2)]
    rw [<- Int.add_assoc (2 * k1 * (2 * k2)) (-(2 * k1 * (2 * k2)) + 2 * k2) (-(2 * k1))]
    rw [<- Int.add_assoc (2 * k1 * (2 * k2)) (-(2 * k1 * (2 * k2))) (2 * k2), Int.add_right_neg, Int.zero_add]
    rw [<- @Int.sub_eq_add_neg (2 * k2) (2 * k1), <- Int.mul_sub 2 k2 k1]
  rw [hid]
  exact Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.sub_nonneg_of_le hk)

theorem even_first_dimer_double : 1 * evenIdx 1 = 2 * oddIdx 1 := by
  decide

theorem lossDecay_nonpos {alpha ampSq : Int} (ha : 0 <= alpha) (hm : 0 <= ampSq) :
    lossDecay alpha ampSq <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) ha) hm)

theorem lossDecay_zero_alpha (ampSq : Int) : lossDecay 0 ampSq = 0 := by
  unfold lossDecay
  rw [Int.mul_zero, Int.zero_mul, Int.neg_zero]

theorem lossDecay_zero_amp (alpha : Int) : lossDecay alpha 0 = 0 := by
  unfold lossDecay
  rw [Int.mul_zero, Int.neg_zero]

theorem lossDecay_anti_alpha {a1 a2 ampSq : Int} (hm : 0 <= ampSq) (ha : a1 <= a2) :
    lossDecay a2 ampSq <= lossDecay a1 ampSq := by
  unfold lossDecay
  exact Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left ha (by decide : (0 : Int) <= 2)) hm)

theorem lossDecay_anti_amp {alpha m1 m2 : Int} (ha : 0 <= alpha) (hm : m1 <= m2) :
    lossDecay alpha m2 <= lossDecay alpha m1 := by
  unfold lossDecay
  exact Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hm (Int.mul_nonneg (by decide : (0 : Int) <= 2) ha))

theorem lossDecay_neg {alpha ampSq : Int} (ha : 0 < alpha) (hm : 0 < ampSq) :
    lossDecay alpha ampSq < 0 := by
  unfold lossDecay
  have hp := Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 2) ha) hm
  have h := Int.add_lt_add_left hp (-(2 * alpha * ampSq))
  rw [Int.add_zero, Int.add_left_neg] at h
  exact h

theorem lossDecay_scale_amp (c alpha ampSq : Int) :
    lossDecay alpha (c * ampSq) = c * lossDecay alpha ampSq := by
  unfold lossDecay
  rw [<- Int.mul_assoc (2 * alpha) c ampSq, Int.mul_comm (2 * alpha) c, Int.mul_assoc c (2 * alpha) ampSq, Int.mul_neg]

theorem oddIdx_step_succ (k : Int) : oddIdx (k + 1) = oddIdx k + 2 := by
  unfold oddIdx
  rw [Int.mul_add 2 k 1, Int.mul_one, @Int.sub_eq_add_neg (2 * k + 2) 1, Int.add_assoc (2 * k) 2 (-1)]
  rw [Int.add_comm 2 (-1), <- Int.add_assoc (2 * k) (-1) 2, <- @Int.sub_eq_add_neg (2 * k) 1]

theorem evenIdx_step_succ (k : Int) : evenIdx (k + 1) = evenIdx k + 2 := by
  unfold evenIdx
  rw [Int.mul_add 2 k 1, Int.mul_one]

theorem dimer_sum_odd_even (k : Int) : oddIdx k + evenIdx k = 4 * k - 1 := by
  unfold oddIdx evenIdx
  rw [@Int.sub_eq_add_neg (2 * k) 1, Int.add_assoc (2 * k) (-1) (2 * k), Int.add_comm (-1) (2 * k)]
  rw [<- Int.add_assoc (2 * k) (2 * k) (-1), <- Int.add_mul 2 2 k, <- @Int.sub_eq_add_neg ((2 + 2) * k) 1]
  rfl

theorem hop_couple_symm (v : Int) : v * v = (-v) * (-v) := (Int.neg_mul_neg v v).symm

theorem nonneg_evenIdx_double (k : Int) : evenIdx (2 * k) = 4 * k := by
  unfold evenIdx
  rw [<- Int.mul_assoc 2 2 k]
  rfl

end BicWaveguideDimerHopping
