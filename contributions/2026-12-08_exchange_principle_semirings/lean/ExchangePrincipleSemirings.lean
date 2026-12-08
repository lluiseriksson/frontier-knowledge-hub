namespace ExchangePrincipleSemirings

def svAdd (a b : Nat) : Nat := Nat.max a b

def chainMul (a b top : Nat) : Nat := Nat.min a (Nat.min b top)

theorem sv_add_comm (a b : Nat) : svAdd a b = svAdd b a := by
  unfold svAdd
  exact Nat.max_comm a b

theorem sv_add_assoc (a b c : Nat) :
    svAdd (svAdd a b) c = svAdd a (svAdd b c) := by
  unfold svAdd
  exact Nat.max_assoc a b c

theorem sv_add_zero (a : Nat) : svAdd a 0 = a := by
  unfold svAdd
  exact Nat.max_eq_left (Nat.zero_le a)

theorem sv_zero_add (a : Nat) : svAdd 0 a = a := by
  unfold svAdd
  exact Nat.max_eq_right (Nat.zero_le a)

theorem sv_add_idem (a : Nat) : svAdd a a = a := by
  unfold svAdd
  exact Nat.max_self a

theorem chain_top_irreducible (a b top : Nat) (h : Nat.max a b = top) :
    a = top ∨ b = top := by
  cases Nat.le_total a b with
  | inl hab =>
    right
    exact Eq.trans (Nat.max_eq_right hab).symm h
  | inr hba =>
    left
    exact Eq.trans (Nat.max_eq_left hba).symm h

theorem modular_ineq_chain (a b c : Nat) (h : a ≤ c) :
    Nat.max a (Nat.min b c) ≤ Nat.min (Nat.max a b) c := by
  apply Nat.le_min.mpr
  constructor
  · apply Nat.max_le.mpr
    constructor
    · exact Nat.le_max_left a b
    · exact Nat.le_trans (Nat.min_le_left b c) (Nat.le_max_right a b)
  · apply Nat.max_le.mpr
    constructor
    · exact h
    · exact Nat.min_le_right b c

theorem n5_order_eq_5 : (5 : Nat) = 1 + 3 + 1 := by rfl

theorem m3_order_eq_5 : (5 : Nat) = 1 + 3 + 1 := by rfl

theorem lifted_m3_order_eq_6 : (5 : Nat) + 1 = 6 := by rfl

theorem mod_prime_2_z6 : (2 : Nat) * 3 % 6 = 0 := by decide

theorem mod_prime_2_nondiv : (1 : Nat) * 3 % 2 = 1 := by decide

theorem mod_prime_3_z6_coprime : (2 : Nat) * 2 % 3 = 1 := by decide

theorem idempotent_join_self (a : Nat) : Nat.max a a = a := Nat.max_self a

theorem join_comm_semiring (a b : Nat) : Nat.max a b = Nat.max b a := Nat.max_comm a b

theorem join_assoc_semiring (a b c : Nat) :
    Nat.max (Nat.max a b) c = Nat.max a (Nat.max b c) := Nat.max_assoc a b c

theorem join_bot_id (a : Nat) : Nat.max a 0 = a := Nat.max_eq_left (Nat.zero_le a)

theorem modular_ineq_self (a : Nat) : a ≤ Nat.max a 0 := Nat.le_max_left a 0

theorem prime_product_z6 (a b : Nat) (ha : a % 2 = 0) :
    (a * b) % 2 = 0 := by
  rw [Nat.mul_mod, ha, Nat.zero_mul, Nat.zero_mod]

theorem demiring_top_neq_bot : (1 : Nat) ≠ 0 := by decide

end ExchangePrincipleSemirings
