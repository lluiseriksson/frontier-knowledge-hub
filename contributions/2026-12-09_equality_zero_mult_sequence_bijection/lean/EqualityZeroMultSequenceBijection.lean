namespace EqualityZeroMultSequenceBijection

def revNegSum (a1 a2 b1 b2 : Int) : Int := ((-a2) + (-a1)) + (b1 + b2)
def tN1 (n : Int) : Int := n + 1
def t1K (k : Int) : Int := k + 1
def twoTN2 (n : Int) : Int := (n + 2) * (n + 1)
def hillP2Num (z : Int) : Int := 1 + z * z

theorem thm01_order_reversing_neg (a1 a2 : Int) (h : a1 ≤ a2) :
    -a2 ≤ -a1 := Int.neg_le_neg h

theorem thm02_order_reversing_iff (a1 a2 : Int) :
    -a2 ≤ -a1 ↔ a1 ≤ a2 :=
  ⟨fun h => by have hn := Int.neg_le_neg h; rw [Int.neg_neg, Int.neg_neg] at hn; exact hn,
   Int.neg_le_neg⟩

theorem thm03_bijection_zero_sum (a1 a2 b1 b2 : Int) (h : a1 + a2 = b1 + b2) :
    revNegSum a1 a2 b1 b2 = 0 := by
  dsimp [revNegSum]
  have hna : -(a1 + a2) = -a1 + -a2 := Int.neg_add
  rw [Int.add_comm (-a2) (-a1), ← hna, h, Int.add_left_neg]

theorem thm04_bijection_sum_converse (a1 a2 b1 b2 : Int) (h : revNegSum a1 a2 b1 b2 = 0) :
    a1 + a2 = b1 + b2 := by
  dsimp [revNegSum] at h
  have hna : -(a1 + a2) = -a1 + -a2 := Int.neg_add
  rw [Int.add_comm (-a2) (-a1), ← hna] at h
  have ha := congrArg (fun z => z + (a1 + a2)) h
  rw [Int.zero_add, Int.add_comm (-(a1 + a2)) (b1 + b2), Int.add_assoc, Int.add_left_neg, Int.add_zero] at ha
  exact ha.symm

theorem thm05_bijection_involution (a : Int) : -(-a) = a := Int.neg_neg a

theorem thm06_zero_fixed_under_neg : -(0 : Int) = 0 := by decide

theorem thm07_zero_preserving_iff (a : Int) : -a = 0 ↔ a = 0 :=
  ⟨fun h => by have hn := congrArg Neg.neg h; rw [Int.neg_neg, Int.neg_zero] at hn; exact hn,
   fun h => by rw [h, Int.neg_zero]⟩

theorem thm08_tn1_at_one : tN1 1 = 2 := by decide

theorem thm09_t1k_symm_tn1 (n : Int) : tN1 n = t1K n := by rfl

theorem thm10_two_tn2_step (n : Int) :
    twoTN2 (n + 1) - twoTN2 n = 2 * (n + 2) := by
  dsimp [twoTN2]
  have hn1 : (n + 1) + 2 = n + 3 := by
    rw [Int.add_assoc, (by decide : (1 : Int) + 2 = 3)]
  have hn2 : (n + 1) + 1 = n + 2 := by
    rw [Int.add_assoc, (by decide : (1 : Int) + 1 = 2)]
  rw [hn1, hn2, Int.mul_comm (n + 3) (n + 2), ← Int.mul_sub (n + 2) (n + 3) (n + 1)]
  have hs : (n + 3) - (n + 1) = 2 := by
    have s1 : (n + 3) - (n + 1) = (n + 3) + -(n + 1) := Int.sub_eq_add_neg
    rw [s1, Int.neg_add, Int.add_assoc n 3 (-n + -1), Int.add_comm 3 (-n + -1),
        ← Int.add_assoc n (-n + -1) 3, ← Int.add_assoc n (-n) (-1),
        Int.add_right_neg, Int.zero_add]
    decide
  rw [hs, Int.mul_comm (n + 2) 2]

theorem thm11_two_tn2_nonneg (n : Int) (hn : -1 ≤ n) :
    0 ≤ twoTN2 n := by
  dsimp [twoTN2]
  have h1 : 0 ≤ n + 1 := by
    have ha := Int.add_le_add_right hn 1
    rw [Int.add_left_neg] at ha
    exact ha
  have h2 : 0 ≤ n + 2 := Int.le_trans h1 (Int.add_le_add_left (by decide : (1 : Int) ≤ 2) n)
  exact Int.mul_nonneg h2 h1

theorem thm12_two_tn2_monotone (n1 n2 : Int) (hn : -1 ≤ n1) (h : n1 ≤ n2) :
    twoTN2 n1 ≤ twoTN2 n2 := by
  dsimp [twoTN2]
  have h1 : 0 ≤ n1 + 1 := by
    have ha := Int.add_le_add_right hn 1
    rw [Int.add_left_neg] at ha
    exact ha
  have h2 : 0 ≤ n2 + 2 := Int.le_trans h1 (Int.le_trans (Int.add_le_add_right h 1) (Int.add_le_add_left (by decide : (1 : Int) ≤ 2) n2))
  exact Int.mul_le_mul (Int.add_le_add_right h 2) (Int.add_le_add_right h 1) h1 h2

theorem thm13_tn2_exceeds_tn1 (n : Int) (hn : 0 ≤ n) :
    2 * tN1 n ≤ twoTN2 n := by
  dsimp [tN1, twoTN2]
  have h2 : 2 ≤ n + 2 := by
    have ha := Int.add_le_add_right hn 2
    rw [Int.zero_add] at ha
    exact ha
  have h1 : 0 ≤ n + 1 := Int.add_nonneg hn (by decide : (0 : Int) ≤ 1)
  exact Int.mul_le_mul_of_nonneg_right h2 h1

theorem thm14_hilbert_p2_num_pos (z : Int) : 0 < hillP2Num z := by
  dsimp [hillP2Num]
  have hz : 0 ≤ z * z := by
    cases Int.le_total 0 z with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -z := Int.neg_nonneg.mpr h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  have ha := Int.add_le_add_left hz 1
  rw [Int.add_zero] at ha
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha

theorem thm15_hilbert_p2_at_one : hillP2Num 1 = 2 := by decide

theorem thm16_hilbert_p2_even (z : Int) : hillP2Num (-z) = hillP2Num z := by
  dsimp [hillP2Num]
  have hz : (-z) * (-z) = z * z := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hz]

theorem thm17_singleton_tn1_match (k : Int) : t1K k = k + 1 := by rfl

theorem thm18_ehr_denom_p1_zero_sum (z : Int) : (1 - z) * (1 - z) ≥ 0 := by
  cases Int.le_total 0 (1 - z) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -(1 - z) := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm19_bijection_preserves_pos_count (a1 a2 b1 b2 : Int) (h : a2 = b1 ∧ a1 = b2) :
    revNegSum a1 a2 b1 b2 = 0 := by
  dsimp [revNegSum]
  rw [← h.1, ← h.2]
  have hna : -(a1 + a2) = -a1 + -a2 := Int.neg_add
  have s1 : (-a2 + -a1) + (a2 + a1) = 0 := by
    rw [Int.add_comm (-a2) (-a1), ← hna, Int.add_comm a2 a1, Int.add_left_neg]
  exact s1

theorem thm20_two_tn2_at_two : twoTN2 2 = 12 := by decide

end EqualityZeroMultSequenceBijection
