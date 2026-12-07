namespace BernoulliTypePolynomialsIdentities

def reflectionShift (n : Nat) (x : Int) (bPrev : Int) : Int :=
  n * x * bPrev

def qDegreeTermCount (n : Nat) : Nat :=
  n / 2 + 1

def binomCoeff : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomCoeff n k + binomCoeff n (k + 1)

def berSpecialWeight (k : Nat) (n : Nat) : Nat :=
  k * binomCoeff n k

theorem reflection_zero (x bPrev : Int) :
    reflectionShift 0 x bPrev = 0 := by
  unfold reflectionShift
  change (0 : Int) * x * bPrev = 0
  rw [Int.zero_mul, Int.zero_mul]

theorem reflection_neg_x (n : Nat) (x bPrev : Int) :
    reflectionShift n (-x) bPrev = -reflectionShift n x bPrev := by
  unfold reflectionShift
  rw [Int.mul_neg, Int.neg_mul]

theorem reflection_odd_n_above_one (n : Nat) (x bPrev : Int) :
    reflectionShift n x (-bPrev) = -reflectionShift n x bPrev := by
  unfold reflectionShift
  rw [Int.mul_neg]

theorem q_term_count_even (m : Nat) :
    qDegreeTermCount (2 * m) = m + 1 := by
  unfold qDegreeTermCount
  rw [Nat.mul_comm, Nat.mul_div_left m (by decide : 0 < 2)]

theorem q_term_count_odd (m : Nat) :
    qDegreeTermCount (2 * m + 1) = m + 1 := by
  unfold qDegreeTermCount
  have h1 : (2 * m + 1) / 2 = m := by
    induction m with
    | zero => decide
    | succ k ih =>
      have hrew : 2 * (k + 1) + 1 = (2 * k + 1) + 2 := by
        rw [Nat.mul_add, Nat.mul_one, Nat.add_right_comm]
      rw [hrew, Nat.add_div_right (2 * k + 1) (by decide : 0 < 2), ih]
  rw [h1]

theorem q_term_count_pos (n : Nat) :
    1 <= qDegreeTermCount n := by
  unfold qDegreeTermCount
  exact Nat.le_add_left 1 (n / 2)

theorem binom_k_zero (n : Nat) :
    binomCoeff n 0 = 1 := by
  cases n <;> rfl

theorem binom_pascal (n k : Nat) :
    binomCoeff (n + 1) (k + 1) = binomCoeff n k + binomCoeff n (k + 1) := rfl

theorem binom_self (n : Nat) :
    binomCoeff n n = 1 := by
  induction n with
  | zero => rfl
  | succ m ih =>
    have hgt : binomCoeff m (m + 1) = 0 := by
      clear ih
      induction m with
      | zero => rfl
      | succ k hk =>
        change binomCoeff k (k + 1) + binomCoeff k (k + 2) = 0
        have hgt2 : forall a b, a < b -> binomCoeff a b = 0 := by
          intro a
          induction a with
          | zero =>
            intro b hb
            cases b with
            | zero => cases hb
            | succ b' => rfl
          | succ a' iha =>
            intro b hb
            cases b with
            | zero => cases hb
            | succ b' =>
              change binomCoeff a' b' + binomCoeff a' (b' + 1) = 0
              have h1 : a' < b' := Nat.lt_of_succ_lt_succ hb
              have h2 : a' < b' + 1 := Nat.lt_trans h1 (Nat.lt_succ_self b')
              rw [iha b' h1, iha (b' + 1) h2]
        rw [hk, hgt2 k (k + 2) (Nat.lt_trans (Nat.lt_succ_self k) (Nat.lt_succ_self (k + 1)))]
    change binomCoeff m m + binomCoeff m (m + 1) = 1
    rw [ih, hgt]

theorem binom_one (n : Nat) :
    binomCoeff n 1 = n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    change binomCoeff m 0 + binomCoeff m 1 = m + 1
    rw [binom_k_zero, ih, Nat.add_comm]

theorem ber_weight_zero (n : Nat) :
    berSpecialWeight 0 n = 0 := by
  unfold berSpecialWeight
  exact Nat.zero_mul _

theorem ber_weight_one (n : Nat) :
    berSpecialWeight 1 n = n := by
  unfold berSpecialWeight
  rw [Nat.one_mul, binom_one]

theorem bernoulli_odd_vanish_sample :
    qDegreeTermCount 6 = 4 := by decide

theorem qx_param_one_rhs_n2 : 2 * 1 * 1 = 2 := rfl

theorem qx_param_one_rhs_n4 : 4 * 3 * (2 ^ 2) = 48 := by decide

theorem ber_p_special_n2_sum :
    1 * binomCoeff 2 1 * 2 - 2 * binomCoeff 2 2 * 4 / 2 = 0 := by decide

theorem q_reflection_cancel (qVal shift : Int) :
    (qVal + shift) + (-shift) = qVal := by
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem one_param_kernel_at_zero (n k : Nat) :
    n >= k -> (1 : Int) ^ (n - k) = 1 := by
  intro _
  exact Int.one_pow

theorem double_sum_sign_square (s : Int) (hs : s = 1 ∨ s = -1) :
    s * s = 1 := by
  cases hs with
  | inl h => rw [h]; rfl
  | inr h => rw [h]; rfl

theorem degree_even_half_mul_two (m : Nat) :
    2 * m / 2 = m := by
  rw [Nat.mul_comm, Nat.mul_div_left m (by decide : 0 < 2)]

end BernoulliTypePolynomialsIdentities
