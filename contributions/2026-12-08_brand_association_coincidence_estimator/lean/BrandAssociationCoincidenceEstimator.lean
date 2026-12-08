/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11509
  Tannenbaum — Category-Specific Brand Association Coincidence Estimator
  (20 theorems, Init-only).
-/

namespace BrandAssociationCoincidenceEstimator

def pairCnt (n : Nat) : Nat := n * (n - 1)

def pairDen (Nc uc : Nat) : Nat := (Nc - uc) * (Nc - uc - 1)

def dotAssoc2 (a1 a2 b1 b2 : Int) : Int := a1 * b1 + a2 * b2

theorem pairCnt_zero : pairCnt 0 = 0 := rfl

theorem pairCnt_one : pairCnt 1 = 0 := rfl

theorem pairCnt_two : pairCnt 2 = 2 := rfl

theorem pairCnt_eq_zero_of_le_one {n : Nat} (h : n <= 1) : pairCnt n = 0 := by
  cases n with
  | zero => rfl
  | succ k =>
    cases k with
    | zero => rfl
    | succ m => exact absurd h (Nat.not_le_of_gt (Nat.succ_lt_succ (Nat.succ_pos m)))

theorem pairCnt_mono {a b : Nat} (h : a <= b) : pairCnt a <= pairCnt b :=
  Nat.mul_le_mul h (Nat.sub_le_sub_right h 1)

theorem pairCnt_pos_of_two_le {n : Nat} (h : 2 <= n) : 0 < pairCnt n :=
  Nat.mul_pos (Nat.lt_of_lt_of_le (by decide) h) (Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide) h))

theorem pairCnt_superadd (a b : Nat) : pairCnt a + pairCnt b <= pairCnt (a + b) := by
  unfold pairCnt
  have h1 : a - 1 <= a + b - 1 := Nat.sub_le_sub_right (Nat.le_add_right a b) 1
  have h2 : b - 1 <= a + b - 1 := Nat.sub_le_sub_right (Nat.le_add_left b a) 1
  have hm1 : a * (a - 1) <= a * (a + b - 1) := Nat.mul_le_mul_left a h1
  have hm2 : b * (b - 1) <= b * (a + b - 1) := Nat.mul_le_mul_left b h2
  have hs := Nat.add_le_add hm1 hm2
  rw [<- Nat.add_mul a b (a + b - 1)] at hs
  exact hs

theorem pairCnt_three_le (a b c : Nat) :
    pairCnt a + pairCnt b + pairCnt c <= pairCnt (a + b + c) :=
  Nat.le_trans (Nat.add_le_add_right (pairCnt_superadd a b) (pairCnt c)) (pairCnt_superadd (a + b) c)

theorem pairDen_zero_all (Nc : Nat) : pairDen Nc Nc = 0 := by
  unfold pairDen
  rw [Nat.sub_self, Nat.zero_mul]

theorem pairDen_eq_pairCnt (Nc uc : Nat) : pairDen Nc uc = pairCnt (Nc - uc) := rfl

theorem pairDen_anti_uc {Nc u1 u2 : Nat} (h : u1 <= u2) :
    pairDen Nc u2 <= pairDen Nc u1 :=
  pairCnt_mono (Nat.sub_le_sub_left h Nc)

theorem pairDen_mono_Nc {n1 n2 uc : Nat} (h : n1 <= n2) :
    pairDen n1 uc <= pairDen n2 uc :=
  pairCnt_mono (Nat.sub_le_sub_right h uc)

theorem dotAssoc2_comm (a1 a2 b1 b2 : Int) :
    dotAssoc2 a1 a2 b1 b2 = dotAssoc2 b1 b2 a1 a2 := by
  unfold dotAssoc2
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem dotAssoc2_nonneg {a1 a2 b1 b2 : Int}
    (ha1 : 0 <= a1) (ha2 : 0 <= a2) (hb1 : 0 <= b1) (hb2 : 0 <= b2) :
    0 <= dotAssoc2 a1 a2 b1 b2 :=
  Int.add_nonneg (Int.mul_nonneg ha1 hb1) (Int.mul_nonneg ha2 hb2)

theorem dotAssoc2_le_one {a1 a2 b1 b2 S : Int}
    (ha1 : 0 <= a1) (ha2 : 0 <= a2) (hb1 : 0 <= b1) (hb2 : 0 <= b2)
    (has : a1 + a2 = S) (hbs : b1 + b2 <= S) (hS : 0 <= S) :
    dotAssoc2 a1 a2 b1 b2 <= S * S := by
  unfold dotAssoc2
  have h1 : b1 <= S := by
    have h := Int.add_le_add_left hb2 b1
    rw [Int.add_zero] at h
    exact Int.le_trans h hbs
  have h2 : b2 <= S := by
    have h := Int.add_le_add_right hb1 b2
    rw [Int.zero_add] at h
    exact Int.le_trans h hbs
  have hm1 : a1 * b1 <= a1 * S := Int.mul_le_mul_of_nonneg_left h1 ha1
  have hm2 : a2 * b2 <= a2 * S := Int.mul_le_mul_of_nonneg_left h2 ha2
  have hs := Int.add_le_add hm1 hm2
  rw [<- Int.add_mul a1 a2 S, has] at hs
  have _ := hS
  exact hs

theorem dotAssoc2_zero_a (b1 b2 : Int) : dotAssoc2 0 0 b1 b2 = 0 := by
  unfold dotAssoc2
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem dotAssoc2_self_nonneg (a1 a2 : Int) : 0 <= dotAssoc2 a1 a2 a1 a2 := by
  have sq : ∀ u : Int, 0 <= u * u := fun u => by
    cases (inferInstance : Decidable (0 <= u)) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse hn =>
      have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
      have hm := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at hm
      exact hm
  unfold dotAssoc2
  exact Int.add_nonneg (sq a1) (sq a2)

theorem pairCnt_sample : pairCnt 5 = 20 := rfl

theorem pairDen_sample : pairDen 12 2 = 90 := rfl

theorem dotAssoc2_sample : dotAssoc2 2 3 4 5 = 23 := rfl

end BrandAssociationCoincidenceEstimator
