/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11293
  Raj, Bhattacharya & Bhattacharyya — SS 433 Jet Polarisation Dilution Bounds
  (20 theorems, Init-only).
-/

namespace Ss433JetPolarisationDilution

def stokesSum (w1 c1 w2 c2 : Int) : Int := w1 * c1 + w2 * c2

def stokesNormSq (q u : Int) : Int := q * q + u * u

def incohBoundSq (w1 w2 : Int) : Int := (w1 + w2) * (w1 + w2)

theorem pol_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem stokesNormSq_nonneg (q u : Int) : 0 <= stokesNormSq q u :=
  Int.add_nonneg (pol_sq_nonneg q) (pol_sq_nonneg u)

theorem stokesNormSq_zero : stokesNormSq 0 0 = 0 := rfl

theorem stokesNormSq_comm (q u : Int) : stokesNormSq q u = stokesNormSq u q := Int.add_comm _ _

theorem stokesNormSq_even (q u : Int) : stokesNormSq (-q) (-u) = stokesNormSq q u := by
  unfold stokesNormSq
  rw [Int.neg_mul_neg q q, Int.neg_mul_neg u u]

theorem stokesTwoPhasor_aligned_sq (w1 w2 c s : Int) (h : c * c + s * s = 1) :
    stokesNormSq (stokesSum w1 c w2 c) (stokesSum w1 s w2 s) = incohBoundSq w1 w2 := by
  unfold stokesNormSq stokesSum incohBoundSq
  rw [<- Int.add_mul w1 w2 c, <- Int.add_mul w1 w2 s]
  rw [Int.mul_assoc (w1 + w2) c ((w1 + w2) * c), <- Int.mul_assoc c (w1 + w2) c, Int.mul_comm c (w1 + w2)]
  rw [Int.mul_assoc (w1 + w2) c c, <- Int.mul_assoc (w1 + w2) (w1 + w2) (c * c)]
  rw [Int.mul_assoc (w1 + w2) s ((w1 + w2) * s), <- Int.mul_assoc s (w1 + w2) s, Int.mul_comm s (w1 + w2)]
  rw [Int.mul_assoc (w1 + w2) s s, <- Int.mul_assoc (w1 + w2) (w1 + w2) (s * s)]
  rw [<- Int.mul_add ((w1 + w2) * (w1 + w2)) (c * c) (s * s), h, Int.mul_one]

theorem incohBoundSq_nonneg (w1 w2 : Int) : 0 <= incohBoundSq w1 w2 := pol_sq_nonneg _

theorem incohBoundSq_symm (w1 w2 : Int) : incohBoundSq w1 w2 = incohBoundSq w2 w1 := by
  unfold incohBoundSq
  rw [Int.add_comm w1 w2]

theorem incohBoundSq_zero_second (w1 : Int) : incohBoundSq w1 0 = w1 * w1 := by
  unfold incohBoundSq
  rw [Int.add_zero]

theorem incohBoundSq_mono {a1 a2 b1 b2 : Int}
    (ha0 : 0 <= a1) (hb0 : 0 <= b1) (ha : a1 <= a2) (hb : b1 <= b2) :
    incohBoundSq a1 b1 <= incohBoundSq a2 b2 := by
  unfold incohBoundSq
  have hs := Int.add_le_add ha hb
  exact Int.mul_le_mul hs hs (Int.add_nonneg ha0 hb0) (Int.add_nonneg (Int.le_trans ha0 ha) (Int.le_trans hb0 hb))

theorem stokesSum_cancel (w c : Int) : stokesSum w c w (-c) = 0 := by
  unfold stokesSum
  rw [Int.mul_neg w c, Int.add_right_neg]

theorem stokesSum_aligned (w1 w2 c : Int) : stokesSum w1 c w2 c = (w1 + w2) * c :=
  (Int.add_mul w1 w2 c).symm

theorem stokesSum_zero_w1 (c1 w2 c2 : Int) : stokesSum 0 c1 w2 c2 = w2 * c2 := by
  unfold stokesSum
  rw [Int.zero_mul, Int.zero_add]

theorem stokesSum_zero_w2 (w1 c1 c2 : Int) : stokesSum w1 c1 0 c2 = w1 * c1 := by
  unfold stokesSum
  rw [Int.zero_mul, Int.add_zero]

theorem dilutedPol_le_max {f p cap : Int} (_hf0 : 0 <= f) (hf1 : f <= 1) (hp0 : 0 <= p) (hp : p <= cap) :
    f * p <= cap := by
  have hm := Int.mul_le_mul_of_nonneg_right hf1 hp0
  rw [Int.one_mul] at hm
  exact Int.le_trans hm hp

theorem dilutedPol_nonneg {f p : Int} (hf : 0 <= f) (hp : 0 <= p) : 0 <= f * p :=
  Int.mul_nonneg hf hp

theorem stokesSum_sample : stokesSum 3 4 2 5 = 22 := rfl

theorem stokesNormSq_sample : stokesNormSq 3 4 = 25 := rfl

theorem incohBoundSq_sample : incohBoundSq 3 4 = 49 := rfl

theorem stokesSum_cancel_sample : stokesSum 5 3 5 (-3) = 0 := rfl

end Ss433JetPolarisationDilution
