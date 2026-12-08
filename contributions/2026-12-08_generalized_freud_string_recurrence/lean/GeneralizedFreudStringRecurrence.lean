namespace GeneralizedFreudStringRecurrence

/-- Parity indicator `Delta_n = n % 2` equal to `(1 - (-1)^n) / 2`. -/
def deltaPar (n : Nat) : Nat := n % 2

/-- Scaled string-equation numerator `n * q + (2 * lamNum + q) * (n % 2)` over denominator `4 * q`. -/
def stringNum (n : Nat) (lamNum q : Int) : Int :=
  (n : Int) * q + if n % 2 = 0 then 0 else 2 * lamNum + q

theorem deltaPar_lt_two (n : Nat) : deltaPar n < 2 := by
  dsimp [deltaPar]
  exact Nat.mod_lt n (by decide : 0 < 2)

theorem deltaPar_le_one (n : Nat) : deltaPar n <= 1 :=
  Nat.le_of_lt_succ (deltaPar_lt_two n)

theorem deltaPar_even (k : Nat) : deltaPar (2 * k) = 0 := by
  dsimp [deltaPar]
  exact Nat.mul_mod_right 2 k

theorem deltaPar_odd (k : Nat) : deltaPar (2 * k + 1) = 1 := by
  dsimp [deltaPar]
  rw [Nat.add_mod, Nat.mul_mod_right 2 k, Nat.zero_add]

theorem deltaPar_zero_or_one (n : Nat) : deltaPar n = 0 \/ deltaPar n = 1 := by
  have h := deltaPar_le_one n
  cases Nat.eq_zero_or_pos (deltaPar n) with
  | inl hz => exact Or.inl hz
  | inr hp => exact Or.inr (Nat.le_antisymm h hp)

theorem classical_freud_half_rhs (n : Nat) (lamNum q : Int) (h : 2 * lamNum + q = 0) :
    stringNum n lamNum q = (n : Int) * q := by
  dsimp [stringNum]
  split
  · exact Int.add_zero _
  · rw [h, Int.add_zero]

theorem even_mode_lambda_independent (k : Nat) (lamNum q : Int) :
    stringNum (2 * k) lamNum q = ((2 * k : Nat) : Int) * q := by
  dsimp [stringNum]
  have hm : (2 * k) % 2 = 0 := Nat.mul_mod_right 2 k
  split
  · exact Int.add_zero _
  · next h => exact absurd hm h

theorem odd_mode_at_one (lamNum q : Int) :
    stringNum 1 lamNum q = 2 * (lamNum + q) := by
  dsimp [stringNum]
  have h1q : (1 : Int) * q = q := Int.one_mul q
  rw [h1q, Int.add_comm q (2 * lamNum + q), Int.add_assoc (2 * lamNum) q q, ← Int.two_mul q]
  rw [← Int.mul_add 2 lamNum q]

theorem stringNum_pos_odd {k : Nat} {lamNum q : Int} (hq : 0 < q) (hlam : 0 < lamNum + q) :
    0 < stringNum (2 * k + 1) lamNum q := by
  dsimp [stringNum]
  have hm : (2 * k + 1) % 2 = 1 := by
    rw [Nat.add_mod, Nat.mul_mod_right 2 k, Nat.zero_add]
  split
  · next h =>
    rw [hm] at h
    exact absurd h (by decide)
  · rw [Int.add_mul (2 * (k : Int)) 1 q, Int.one_mul q]
    rw [Int.add_assoc (2 * (k : Int) * q) q (2 * lamNum + q)]
    have hsum : q + (2 * lamNum + q) = 2 * (lamNum + q) := by
      rw [Int.add_comm q (2 * lamNum + q), Int.add_assoc (2 * lamNum) q q, ← Int.two_mul q]
      rw [← Int.mul_add 2 lamNum q]
    rw [hsum]
    have h2kq : 0 <= 2 * (k : Int) * q :=
      Int.mul_nonneg (Int.mul_nonneg (by decide) (Int.natCast_nonneg k)) (Int.le_of_lt hq)
    exact Int.add_pos_of_nonneg_of_pos h2kq (Int.mul_pos (by decide) hlam)

theorem stringNum_pos_even {k : Nat} {lamNum q : Int} (hk : (0 : Int) < ((2 * k : Nat) : Int)) (hq : 0 < q) :
    0 < stringNum (2 * k) lamNum q := by
  rw [even_mode_lambda_independent]
  exact Int.mul_pos hk hq

theorem weight_integrability_condition {lamNum q : Int} (h : -q < lamNum) :
    0 < lamNum + q := by
  have h1 := Int.add_lt_add_right h q
  rw [Int.add_left_neg] at h1
  exact h1

theorem string_symmetry_factor (n : Nat) : 4 * (n : Int) = (2 * 2) * (n : Int) := rfl

theorem ttrr_degree_step (n : Nat) (hn : 1 <= n) : n - 1 + 2 = n + 1 := by
  have h2 : (n - 1) + 2 = ((n - 1) + 1) + 1 := rfl
  rw [h2, Nat.sub_add_cancel hn]

theorem quartic_exponent_positive (x : Int) : 0 <= (x * x) * (x * x) := by
  have sq : forall y : Int, 0 <= y * y := by
    intro y
    cases Int.le_total 0 y with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -y := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.mul_nonneg (sq x) (sq x)

theorem freud_n1_classical : stringNum 1 (-1) 2 = 2 := by
  decide

theorem freud_n2_classical : stringNum 2 (-1) 2 = 4 := by
  decide

theorem string_step_bilinear_balance (bn s rhs : Int) (h : bn * s = rhs) :
    4 * (bn * s) = 4 * rhs := by
  rw [h]

theorem deltaPar_period_two (n : Nat) : deltaPar (n + 2) = deltaPar n := by
  dsimp [deltaPar]
  exact Nat.add_mod_right n 2

theorem odd_shift_linear_growth {k : Nat} (hk : 0 < k) : 2 * k < 2 * k + 1 := by
  have _ := hk
  exact Nat.lt_succ_self (2 * k)

theorem weight_shift_twice_odd (lamNum q : Int) : 2 * lamNum + 2 * q = 2 * (lamNum + q) :=
  (Int.mul_add 2 lamNum q).symm

end GeneralizedFreudStringRecurrence
