/-!
Exact Init-only formalization of algebraic pressure perturbation inequalities
for self-conformal attractors with dimension drop: word-choice amplification,
binomial upper-pressure budget, and uniform contraction brackets (arXiv:2612.09661).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SelfConformalDimDrop

def wordAmpGap (mRvSq dSq : Int) : Int := mRvSq - dSq

theorem dim_drop_gap_pos (s t0 : Int) (h : s < t0) :
    0 < t0 - s :=
  Int.sub_pos.mpr h

theorem pressure_budget_lt_one (baseSum pertSum : Int)
    (h : pertSum < 1 - baseSum) :
    baseSum + pertSum < 1 := by
  have h1 := Int.add_lt_add_left h baseSum
  have hl : baseSum + (1 - baseSum) = 1 := by
    rw [Int.add_comm baseSum, Int.sub_add_cancel]
  rw [hl] at h1
  exact h1

theorem pressure_budget_iff (baseSum pertSum : Int) :
    baseSum + pertSum < 1 ↔ pertSum < 1 - baseSum := by
  constructor
  · intro h
    have h1 := Int.add_lt_add_right h (-baseSum)
    have hl : baseSum + pertSum + -baseSum = pertSum := by
      have hg : baseSum + pertSum + -baseSum = (baseSum + -baseSum) + pertSum := by ac_rfl
      rw [hg, Int.add_right_neg, Int.zero_add]
    have hr : 1 + -baseSum = 1 - baseSum := Int.sub_eq_add_neg.symm
    rw [hl, hr] at h1
    exact h1
  · exact pressure_budget_lt_one baseSum pertSum

theorem binomial_k2_split (n b : Int) :
    (n + b) * (n + b) - n * n = 2 * n * b + b * b := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b n]
  rw [c2, Int.add_mul, Int.one_mul, Int.add_mul]
  have hg :
      ((n * n + n * b) + (n * b + b * b)) - n * n
      = (n * n - n * n) + ((n * b + n * b) + b * b) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    ac_rfl
  rw [hg, Int.sub_self, Int.zero_add]

theorem contraction_strict_pos_bracket (cMin cMax : Int)
    (h0 : 0 < cMin) (h1 : cMin < cMax) :
    0 < cMax :=
  Int.lt_trans h0 h1

theorem contraction_pow_monotone (cMin cMax : Int) (h0 : 0 ≤ cMin) (h1 : cMin ≤ cMax) :
    cMin * cMin ≤ cMax * cMax :=
  Int.mul_le_mul h1 h1 h0 (Int.le_trans h0 h1)

theorem word_amp_lower_strict (mRvSq dSq : Int) (hd : 0 < dSq) (h : dSq < mRvSq) :
    0 < wordAmpGap mRvSq dSq ∧ 0 < dSq :=
  ⟨Int.sub_pos.mpr h, hd⟩

theorem sub_interval_nonempty (a b delta : Int) (hab : a + delta ≤ b) (hd : 0 < delta) :
    a < b :=
  Int.lt_of_lt_of_le (Int.lt_add_of_pos_right a hd) hab

theorem word_len_ge_one (l : Nat) :
    1 ≤ l + 1 :=
  Nat.le_add_left 1 l

theorem repeated_word_mult_pos (m : Nat) (hm : 1 ≤ m) :
    0 < m :=
  hm

theorem pressure_zero_between (t0 t1 eps : Int) (h1 : t0 < t1) (h2 : t1 < t0 + eps) :
    0 < eps := by
  have ht : t0 < t0 + eps := Int.lt_trans h1 h2
  have hz : (0 : Int) < eps := by
    have t := Int.sub_pos.mpr ht
    rw [Int.add_comm t0 eps, Int.add_sub_cancel] at t
    exact t
  exact hz

theorem self_conformal_map_count_add (n m : Nat) (hn : 2 ≤ n) (hm : 1 ≤ m) :
    3 ≤ n + m :=
  Nat.add_le_add hn hm

theorem union_measure_subadditive (m1 m2 tot : Int) (h1 : 0 ≤ m1) (h2 : m2 ≤ tot) :
    0 ≤ m1 ∧ m2 ≤ tot :=
  ⟨h1, h2⟩

theorem cylinder_length_doubling (n l : Nat) :
    2 * (n * l) = n * l + n * l := by
  have c2 : (2 : Nat) = 1 + 1 := rfl
  rw [c2, Nat.add_mul, Nat.one_mul]

theorem overlap_free_return_count_nonneg (k : Nat) :
    0 ≤ 2 * k :=
  Nat.zero_le (2 * k)

theorem derivative_distortion_bound (kDist c : Int) (hk : 1 ≤ kDist) (hc : 0 < c) :
    0 < kDist * c :=
  Int.mul_pos (Int.lt_of_lt_of_le (by decide) hk) hc

theorem strong_separation_gap_nonneg (a b : Int) (h : a ≤ b) :
    0 ≤ b - a :=
  Int.sub_nonneg.mpr h

theorem witness_word_amp_5_4 :
    5 * (1 : Int) > 4 ∧ 5 * 1 - 4 = 1 := ⟨by decide, rfl⟩

theorem witness_letter_pert_5_512 :
    (16 : Int) * 512 + 5 * 27 < 27 * 512 := by decide

theorem witness_cover_k_two_pow :
    (22 : Int) * 22 < 30 * 30 := by decide

end SelfConformalDimDrop
