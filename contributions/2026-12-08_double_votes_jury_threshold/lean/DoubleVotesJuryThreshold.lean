/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11471
  Dall'Ara — Double Votes Information Aggregation & FIE Thresholds
  (20 theorems, Init-only).
-/

namespace DoubleVotesJuryThreshold

-- Bool indicator: 1 if FIE exists (k1 >= kStar or k2 = kStar), 0 otherwise
def fieExists (k1 k2 kStar : Nat) : Nat :=
  if kStar <= k1 then 1 else if k2 = kStar then 1 else 0

def stageSlack (k1 n : Nat) : Nat := n - k1

def bayesNum (pG m1 : Int) : Int := pG * m1

theorem fieExists_le_one (k1 k2 kStar : Nat) : fieExists k1 k2 kStar <= 1 := by
  unfold fieExists
  split
  · decide
  · split <;> decide

theorem fieExists_first_stage {k1 k2 kStar : Nat} (h : kStar <= k1) :
    fieExists k1 k2 kStar = 1 := by
  unfold fieExists
  split
  · rfl
  · next hn => exact absurd h hn

theorem fieExists_second_exact (k1 kStar : Nat) :
    fieExists k1 kStar kStar = 1 := by
  unfold fieExists
  split
  · rfl
  · split
    · rfl
    · next hn => exact absurd rfl hn

theorem fieExists_unanimity {k2 kStar n : Nat} (hk : kStar <= n) :
    fieExists n k2 kStar = 1 :=
  fieExists_first_stage hk

theorem fieExists_zero_below {k1 k2 kStar : Nat} (h1 : k1 < kStar) (h2 : ¬(k2 = kStar)) :
    fieExists k1 k2 kStar = 0 := by
  unfold fieExists
  split
  · next hle => exact absurd h1 (Nat.not_lt_of_ge hle)
  · rfl

theorem fieExists_implies_cond {k1 k2 kStar : Nat} (h : fieExists k1 k2 kStar = 1) :
    kStar <= k1 \/ k2 = kStar := by
  unfold fieExists at h
  split at h
  · next h1 => exact Or.inl h1
  · split at h
    · next h2 => exact Or.inr h2
    · cases h

theorem stageSlack_zero_unanimity (n : Nat) : stageSlack n n = 0 := Nat.sub_self n

theorem stageSlack_at_zero (n : Nat) : stageSlack 0 n = n := Nat.sub_zero n

theorem stageSlack_anti {a b n : Nat} (h : a <= b) : stageSlack b n <= stageSlack a n :=
  Nat.sub_le_sub_left h n

theorem stageSlack_pos_of_lt {k1 n : Nat} (h : k1 < n) : 0 < stageSlack k1 n :=
  Nat.sub_pos_of_lt h

theorem stageSlack_add_k1 {k1 n : Nat} (h : k1 <= n) : stageSlack k1 n + k1 = n :=
  Nat.sub_add_cancel h

theorem bayesNum_nonneg {pG m1 : Int} (hp : 0 <= pG) (hm : 0 <= m1) :
    0 <= bayesNum pG m1 :=
  Int.mul_nonneg hp hm

theorem bayesNum_mono {pG m1 m2 : Int} (hp : 0 <= pG) (h : m1 <= m2) :
    bayesNum pG m1 <= bayesNum pG m2 :=
  Int.mul_le_mul_of_nonneg_left h hp

theorem bayesNum_zero_p (m1 : Int) : bayesNum 0 m1 = 0 := Int.zero_mul m1

theorem nondeg_bracket_trans {p0 q pn : Int} (h1 : p0 < q) (h2 : q < pn) : p0 < pn :=
  Int.lt_trans h1 h2

theorem nondeg_gap_pos {p0 pn : Int} (h : p0 < pn) : 0 < pn - p0 :=
  Int.sub_pos_of_lt h

theorem quorum_two_stage_trans {k1 kStar n : Nat} (h1 : kStar <= k1) (h2 : k1 <= n) :
    kStar <= n :=
  Nat.le_trans h1 h2

theorem fieExists_sample_hit : fieExists 4 1 3 = 1 := rfl

theorem fieExists_sample_miss : fieExists 1 2 3 = 0 := rfl

theorem stageSlack_sample : stageSlack 3 7 = 4 := rfl

end DoubleVotesJuryThreshold
