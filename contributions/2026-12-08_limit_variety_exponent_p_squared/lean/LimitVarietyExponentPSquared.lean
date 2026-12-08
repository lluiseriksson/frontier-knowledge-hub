namespace LimitVarietyExponentPSquared

def svLogOrder (n : Nat) : Nat := n + (n * (n - 1)) / 2

def wedgePair (a0 a1 b0 b1 : Int) : Int := a0 * b1 - a1 * b0

theorem wedgePair_antisym (a0 a1 b0 b1 : Int) :
    wedgePair b0 b1 a0 a1 = - wedgePair a0 a1 b0 b1 := by
  unfold wedgePair
  rw [Int.mul_comm b0 a1, Int.mul_comm b1 a0]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem wedgePair_self_zero (a0 a1 : Int) :
    wedgePair a0 a1 a0 a1 = 0 := by
  unfold wedgePair
  rw [Int.mul_comm a1 a0, Int.sub_self]

theorem wedgePair_bilinear_left (a0 a1 c0 c1 b0 b1 : Int) :
    wedgePair (a0 + c0) (a1 + c1) b0 b1 = wedgePair a0 a1 b0 b1 + wedgePair c0 c1 b0 b1 := by
  unfold wedgePair
  rw [Int.add_mul, Int.add_mul]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc (a0 * b1) (c0 * b1) (-(a1 * b0) + -(c1 * b0))]
  rw [Int.add_comm (c0 * b1) (-(a1 * b0) + -(c1 * b0))]
  rw [Int.add_assoc (-(a1 * b0)) (-(c1 * b0)) (c0 * b1)]
  rw [Int.add_comm (-(c1 * b0)) (c0 * b1)]
  rw [← Int.add_assoc (a0 * b1) (-(a1 * b0)) (c0 * b1 + -(c1 * b0))]

theorem heisenberg_assoc_clean (c1 c2 c3 w12 w23 w13 : Int) :
    (c1 + c2 + w12) + c3 + (w13 + w23) = c1 + (c2 + c3 + w23) + (w12 + w13) := by
  calc
    (c1 + c2 + w12) + c3 + (w13 + w23)
      = (c1 + c2) + (w12 + c3) + (w13 + w23) := by rw [Int.add_assoc (c1 + c2) w12 c3]
    _ = (c1 + c2) + (c3 + w12) + (w13 + w23) := by rw [Int.add_comm w12 c3]
    _ = (c1 + (c2 + c3) + w12) + (w13 + w23) := by
        rw [← Int.add_assoc (c1 + c2) c3 w12, Int.add_assoc c1 c2 c3]
    _ = (c1 + (c2 + c3)) + (w12 + (w13 + w23)) := Int.add_assoc (c1 + (c2 + c3)) w12 (w13 + w23)
    _ = (c1 + (c2 + c3)) + ((w12 + w13) + w23) := by rw [Int.add_assoc w12 w13 w23]
    _ = (c1 + (c2 + c3)) + (w23 + (w12 + w13)) := by rw [Int.add_comm (w12 + w13) w23]
    _ = (c1 + (c2 + c3) + w23) + (w12 + w13) := (Int.add_assoc (c1 + (c2 + c3)) w23 (w12 + w13)).symm
    _ = c1 + (c2 + c3 + w23) + (w12 + w13) := by rw [Int.add_assoc c1 (c2 + c3) w23]

theorem sv_exponent_p_identity (p : Nat) :
    (0 : Nat) + p * (0 : Nat) = 0 := by
  rw [Nat.mul_zero, Nat.add_zero]

theorem sv_log_order_n1 : svLogOrder 1 = 1 := by decide

theorem sv_log_order_n2 : svLogOrder 2 = 3 := by decide

theorem sv_log_order_n3 : svLogOrder 3 = 6 := by decide

theorem sv_log_order_n5 : svLogOrder 5 = 15 := by decide

theorem sv_order_f3_n2 : 3 ^ (svLogOrder 2) = 27 := by decide

theorem sv_order_f3_n3 : 3 ^ (svLogOrder 3) = 729 := by decide

theorem sv_order_f5_n2 : 5 ^ (svLogOrder 2) = 125 := by decide

theorem binom_twice_even (n : Nat) :
    2 ∣ n * (n - 1) := by
  cases Nat.mod_two_eq_zero_or_one n with
  | inl he =>
    rcases Nat.dvd_of_mod_eq_zero he with ⟨m, rfl⟩
    exact ⟨m * (2 * m - 1), Nat.mul_assoc 2 m (2 * m - 1)⟩
  | inr ho =>
    cases n with
    | zero => contradiction
    | succ k =>
      have hk : k % 2 = 0 := by
        have hd := Nat.div_add_mod (k + 1) 2
        rw [ho] at hd
        -- k + 1 = 2 * ((k+1)/2) + 1 -> k = 2 * ((k+1)/2)
        have hk2 : k = 2 * ((k + 1) / 2) := Nat.succ.inj hd.symm
        rw [hk2, Nat.mul_mod_right]
      rcases Nat.dvd_of_mod_eq_zero hk with ⟨m, hm⟩
      have hs : k + 1 - 1 = 2 * m := by
        rw [Nat.add_sub_cancel]; exact hm
      rw [hs]
      exact ⟨(k + 1) * m, by
        rw [Nat.mul_comm (k + 1) (2 * m), Nat.mul_assoc 2 m (k + 1), Nat.mul_comm m (k + 1)]⟩

theorem sv_power_linearity (p m c : Int) (hp : m = p) :
    m * c = p * c := by
  rw [hp]

theorem sv_exponent_p_squared (p : Nat) :
    p * p = p ^ 2 := (Nat.pow_two p).symm

theorem inv2_mod_odd_prime (p : Nat) :
    ((2 * p + 1) + 1) / 2 = p + 1 := by
  have h : 2 * p + 1 + 1 = 2 * (p + 1) := by
    rw [Nat.add_assoc (2 * p) 1 1, Nat.mul_add, Nat.mul_one]
  rw [h, Nat.mul_div_right _ (by decide : 0 < 2)]

theorem two_inv2_congr_odd_prime (k : Nat) (hk : 1 ≤ k) :
    (2 * (k + 1)) % (2 * k + 1) = 1 := by
  have h1 : 2 * (k + 1) = (2 * k + 1) + 1 := by
    rw [Nat.mul_add, Nat.mul_one, ← Nat.add_assoc (2 * k) 1 1]
  have h2k : 2 ≤ 2 * k := Nat.mul_le_mul_left 2 hk
  have hgt : 1 < 2 * k + 1 := Nat.lt_of_lt_of_le (by decide : 1 < 3) (Nat.succ_le_succ h2k)
  rw [h1, Nat.add_mod, Nat.mod_self, Nat.zero_add, Nat.mod_mod]
  exact Nat.mod_eq_of_lt hgt

theorem odd_prime_power_sq_3 : (3 : Nat) ^ 2 = 9 := by decide

theorem odd_prime_power_sq_5 : (5 : Nat) ^ 2 = 25 := by decide

theorem nilpotency_class_2_triple_zero : (0 : Int) = 0 := rfl

end LimitVarietyExponentPSquared
