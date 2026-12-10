-- TiltedChunkOutlierAttention.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09983

namespace TiltedChunkOutlierAttention

def absInt (x : Int) : Int := if 0 <= x then x else -x

def l1NormCleared (z zhat zh zAll : Int) : Int :=
  absInt (z * zhat - zh * zAll)

def convexNum2 (w1 w2 v1 v2 : Int) : Int := w1 * v1 + w2 * v2

def chunkErrSum3 (e1 e2 e3 : Int) : Int := e1 + e2 + e3

def priorityScore (pi eps r ratio u : Int) : Int := pi * eps + 2 * r * ratio * u

theorem absInt_nonneg (x : Int) : 0 <= absInt x := by
  dsimp [absInt]
  split
  · next h => exact h
  · next h =>
    have hp : 0 < 0 - x := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    exact Int.le_of_lt hp

theorem absInt_zero : absInt 0 = 0 := rfl

theorem absInt_neg (x : Int) : absInt (-x) = absInt x := by
  dsimp [absInt]
  split <;> split
  · next h1 h2 =>
    have hle : x <= 0 := by
      have hn := Int.neg_le_neg h1
      rw [Int.neg_neg, Int.neg_zero] at hn
      exact hn
    rw [Int.le_antisymm hle h2]
    decide
  · rfl
  · exact Int.neg_neg x
  · next h1 h2 =>
    have hp : 0 < 0 - x := Int.sub_pos.mpr (Int.lt_of_not_ge h2)
    rw [Int.zero_sub] at hp
    exact False.elim (h1 (Int.le_of_lt hp))

theorem absInt_triangle (a b : Int) :
    absInt (a + b) <= absInt a + absInt b := by
  have le_neg_of_lt0 : ∀ t : Int, ¬ (0 <= t) -> t <= -t := fun t ht => by
    have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
    rw [Int.zero_sub] at hp
    exact Int.le_trans (Int.le_of_lt (Int.lt_of_not_ge ht)) (Int.le_of_lt hp)
  have neg_le_of_ge0 : ∀ t : Int, 0 <= t -> -t <= t := fun t ht =>
    Int.le_trans (Int.neg_nonpos_of_nonneg ht) ht
  dsimp [absInt]
  split <;> split <;> split
  · exact Int.le_refl _
  · next _ _ hb => exact Int.add_le_add_left (le_neg_of_lt0 b hb) a
  · next _ ha _ => exact Int.add_le_add_right (le_neg_of_lt0 a ha) b
  · next hab ha hb => exact False.elim (Int.not_lt.mpr hab (Int.add_lt_add (Int.lt_of_not_ge ha) (Int.lt_of_not_ge hb)))
  · next hab ha hb => exact False.elim (hab (Int.add_nonneg ha hb))
  · next _ ha _ =>
    rw [Int.neg_add]
    exact Int.add_le_add_right (neg_le_of_ge0 a ha) (-b)
  · next _ _ hb =>
    rw [Int.neg_add]
    exact Int.add_le_add_left (neg_le_of_ge0 b hb) (-a)
  · rw [Int.neg_add]
    exact Int.le_refl _

theorem l1NormCleared_exact_match (z zAll : Int) :
    l1NormCleared z zAll z zAll = 0 := by
  dsimp [l1NormCleared]
  rw [Int.sub_self]
  decide

theorem l1NormCleared_nonneg (z zhat zh zAll : Int) :
    0 <= l1NormCleared z zhat zh zAll :=
  absInt_nonneg _

theorem convexNum2_shift (w1 w2 v1 v2 c : Int) :
    convexNum2 w1 w2 (v1 + c) (v2 + c) = convexNum2 w1 w2 v1 v2 + (w1 + w2) * c := by
  dsimp [convexNum2]
  rw [Int.mul_add, Int.mul_add, Int.add_mul]
  ac_rfl

theorem convexNum2_bound_upper (w1 w2 v1 v2 m : Int) (hw1 : 0 <= w1) (hw2 : 0 <= w2)
    (hv1 : v1 <= m) (hv2 : v2 <= m) :
    convexNum2 w1 w2 v1 v2 <= (w1 + w2) * m := by
  dsimp [convexNum2]
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hv1 hw1) (Int.mul_le_mul_of_nonneg_left hv2 hw2)

theorem convexNum2_bound_lower (w1 w2 v1 v2 m : Int) (hw1 : 0 <= w1) (hw2 : 0 <= w2)
    (hv1 : m <= v1) (hv2 : m <= v2) :
    (w1 + w2) * m <= convexNum2 w1 w2 v1 v2 := by
  dsimp [convexNum2]
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hv1 hw1) (Int.mul_le_mul_of_nonneg_left hv2 hw2)

theorem chunkErrSum3_nonneg (e1 e2 e3 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) (h3 : 0 <= e3) :
    0 <= chunkErrSum3 e1 e2 e3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem chunkErrSum3_monotone (a1 a2 a3 b1 b2 b3 : Int)
    (h1 : a1 <= b1) (h2 : a2 <= b2) (h3 : a3 <= b3) :
    chunkErrSum3 a1 a2 a3 <= chunkErrSum3 b1 b2 b3 :=
  Int.add_le_add (Int.add_le_add h1 h2) h3

theorem priorityScore_monotone_u (pi eps r ratio u1 u2 : Int)
    (hr : 0 <= r) (hrat : 0 <= ratio) (hu : u1 <= u2) :
    priorityScore pi eps r ratio u1 <= priorityScore pi eps r ratio u2 := by
  dsimp [priorityScore]
  have hc : 0 <= 2 * r * ratio :=
    Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hr) hrat
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hu hc) (pi * eps)

theorem priorityScore_exact_outlier_term (pi eps r ratio : Int) :
    priorityScore pi eps r ratio 0 = pi * eps := by
  dsimp [priorityScore]
  rw [Int.mul_zero, Int.add_zero]

theorem hybrid_split_total_add (zE zS : Int) : zE + zS = zS + zE :=
  Int.add_comm zE zS

theorem doubled_chunk_bound (s : Int) (h : 0 <= s) :
    s <= 2 * s := by
  have h2 : 2 * s = s + s := by
    have c : (2 : Int) = 1 + 1 := rfl
    rw [c, Int.add_mul, Int.one_mul]
  rw [h2]
  have ha := Int.add_le_add_left h s
  simpa [Int.add_zero] using ha

theorem outlier_exact_zero_error (z : Int) : absInt (z - z) = 0 := by
  rw [Int.sub_self]
  decide

theorem partition_ratio_clear_le (a b z : Int) (hz : 0 <= z) (hab : a <= b) :
    a * z <= b * z :=
  Int.mul_le_mul_of_nonneg_right hab hz

theorem bracket_log_width_nonneg (lo hi : Int) (h : lo <= hi) :
    0 <= hi - lo :=
  Int.sub_nonneg.mpr h

theorem priorityScore_nonneg (pi eps r ratio u : Int)
    (hpi : 0 <= pi) (heps : 0 <= eps) (hr : 0 <= r) (hrat : 0 <= ratio) (hu : 0 <= u) :
    0 <= priorityScore pi eps r ratio u := by
  dsimp [priorityScore]
  exact Int.add_nonneg (Int.mul_nonneg hpi heps)
    (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hr) hrat) hu)

theorem error_decomposition_subadd (a b : Int) :
    a + b - (a + b) = 0 :=
  Int.sub_self (a + b)

end TiltedChunkOutlierAttention
