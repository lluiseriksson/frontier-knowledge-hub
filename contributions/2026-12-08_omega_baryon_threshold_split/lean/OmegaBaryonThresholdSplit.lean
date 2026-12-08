/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11184
  Luo & Wang — Omega Baryon Two-Body Decay Threshold Q-Values & Regge Linear Mass-Squared Steps
  (20 theorems, Init-only).
-/

namespace OmegaBaryonThresholdSplit

def decayQ (mRes m1 m2 : Int) : Int := mRes - (m1 + m2)

def reggeM2 (m0sq slope n : Int) : Int := m0sq + n * slope

theorem decayQ_open_iff_above {mRes m1 m2 : Int} (h : m1 + m2 <= mRes) :
    0 <= decayQ mRes m1 m2 :=
  Int.sub_nonneg_of_le h

theorem decayQ_closed_iff_below {mRes m1 m2 : Int} (h : mRes <= m1 + m2) :
    decayQ mRes m1 m2 <= 0 :=
  Int.sub_nonpos_of_le h

theorem decayQ_at_threshold (m1 m2 : Int) : decayQ (m1 + m2) m1 m2 = 0 := by
  unfold decayQ
  exact Int.sub_self (m1 + m2)

theorem decayQ_swap_daughters (mRes m1 m2 : Int) : decayQ mRes m1 m2 = decayQ mRes m2 m1 := by
  unfold decayQ
  rw [Int.add_comm m1 m2]

theorem decayQ_channel_gap (mRes mA mB mK : Int) :
    decayQ mRes mA mK - decayQ mRes mB mK = mB - mA := by
  unfold decayQ
  rw [@Int.sub_eq_add_neg (mRes - (mA + mK)) (mRes - (mB + mK)), @Int.neg_sub mRes (mB + mK)]
  rw [@Int.sub_eq_add_neg mRes (mA + mK), @Int.sub_eq_add_neg (mB + mK) mRes, @Int.neg_add mA mK]
  rw [Int.add_comm (mB + mK) (-mRes)]
  rw [<- Int.add_assoc (mRes + (-mA + -mK)) (-mRes) (mB + mK)]
  rw [Int.add_assoc mRes (-mA + -mK) (-mRes), Int.add_comm (-mA + -mK) (-mRes)]
  rw [<- Int.add_assoc mRes (-mRes) (-mA + -mK), Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm (-mA) (-mK), Int.add_comm mB mK]
  rw [<- Int.add_assoc (-mK + -mA) mK mB, Int.add_assoc (-mK) (-mA) mK]
  rw [Int.add_comm (-mA) mK, <- Int.add_assoc (-mK) mK (-mA), Int.add_left_neg, Int.zero_add]
  rw [Int.add_comm (-mA) mB, <- @Int.sub_eq_add_neg mB mA]

theorem decayQ_mono_res {m1 m2 d1 d2 : Int} (hm : m1 <= m2) :
    decayQ m1 d1 d2 <= decayQ m2 d1 d2 := by
  unfold decayQ
  exact Int.sub_le_sub_right hm (d1 + d2)

theorem decayQ_anti_d1 {mRes a1 a2 d2 : Int} (ha : a1 <= a2) :
    decayQ mRes a2 d2 <= decayQ mRes a1 d2 := by
  unfold decayQ
  exact Int.sub_le_sub_left (Int.add_le_add_right ha d2) mRes

theorem decayQ_anti_d2 {mRes d1 b1 b2 : Int} (hb : b1 <= b2) :
    decayQ mRes d1 b2 <= decayQ mRes d1 b1 := by
  unfold decayQ
  exact Int.sub_le_sub_left (Int.add_le_add_left hb d1) mRes

theorem decayQ_shift_recoil (mRes m1 m2 d : Int) :
    decayQ (mRes + d) (m1 + d) m2 = decayQ mRes m1 m2 := by
  unfold decayQ
  rw [Int.add_assoc m1 d m2, Int.add_comm d m2, <- Int.add_assoc m1 m2 d, Int.add_sub_add_right]

theorem decayQ_scale (k mRes m1 m2 : Int) :
    decayQ (k * mRes) (k * m1) (k * m2) = k * decayQ mRes m1 m2 := by
  unfold decayQ
  rw [<- Int.mul_add k m1 m2, <- Int.mul_sub k mRes (m1 + m2)]

theorem reggeM2_ground (m0sq slope : Int) : reggeM2 m0sq slope 0 = m0sq := by
  unfold reggeM2
  rw [Int.zero_mul, Int.add_zero]

theorem reggeM2_step (m0sq slope n : Int) : reggeM2 m0sq slope (n + 1) = reggeM2 m0sq slope n + slope := by
  unfold reggeM2
  rw [Int.add_mul n 1 slope, Int.one_mul, Int.add_assoc m0sq (n * slope) slope]

theorem reggeM2_gap (m0sq slope n1 n2 : Int) :
    reggeM2 m0sq slope n2 - reggeM2 m0sq slope n1 = (n2 - n1) * slope := by
  unfold reggeM2
  rw [@Int.sub_eq_add_neg (m0sq + n2 * slope) (m0sq + n1 * slope), @Int.neg_add m0sq (n1 * slope)]
  rw [Int.add_assoc m0sq (n2 * slope) (-m0sq + -(n1 * slope)), Int.add_comm (n2 * slope) (-m0sq + -(n1 * slope))]
  rw [<- Int.add_assoc m0sq (-m0sq + -(n1 * slope)) (n2 * slope), <- Int.add_assoc m0sq (-m0sq) (-(n1 * slope))]
  rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-(n1 * slope)) (n2 * slope)]
  rw [<- @Int.sub_eq_add_neg (n2 * slope) (n1 * slope), <- Int.sub_mul n2 n1 slope]

theorem reggeM2_mono_n {m0sq slope n1 n2 : Int} (hs : 0 <= slope) (hn : n1 <= n2) :
    reggeM2 m0sq slope n1 <= reggeM2 m0sq slope n2 := by
  unfold reggeM2
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hn hs) m0sq

theorem reggeM2_mono_slope {m0sq s1 s2 n : Int} (hn : 0 <= n) (hs : s1 <= s2) :
    reggeM2 m0sq s1 n <= reggeM2 m0sq s2 n := by
  unfold reggeM2
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hs hn) m0sq

theorem reggeM2_ge_ground {m0sq slope n : Int} (hs : 0 <= slope) (hn : 0 <= n) :
    m0sq <= reggeM2 m0sq slope n := by
  unfold reggeM2
  have h1 := Int.add_le_add_left (Int.mul_nonneg hn hs) m0sq
  rw [Int.add_zero] at h1
  exact h1

theorem decayQ_res2012_xik_sample : decayQ 20124 13150 4940 = 2034 := rfl

theorem decayQ_res2012_xistark_sample : decayQ 20124 15320 4940 = -136 := by decide

theorem decayQ_res2250_xistark_sample : decayQ 2251 1532 494 = 225 := rfl

theorem reggeM2_sample : reggeM2 2797 1070 2 = 4937 := rfl

end OmegaBaryonThresholdSplit
