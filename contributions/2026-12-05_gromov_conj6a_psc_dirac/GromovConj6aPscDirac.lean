namespace GromovConj6aPscDirac

theorem t01_even_dim (k : Nat) (hk : 1 ≤ k) : 2 ≤ 2 * k :=
  Nat.mul_le_mul_left 2 hk

theorem t02_dim_mod2 (k : Nat) : (2 * k) % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem t03_top_cohom_deg (k : Nat) : k * 2 = 2 * k :=
  Nat.mul_comm k 2

theorem t04_form_deg_one_plus_one : (1 : Nat) + 1 = 2 := by rfl

theorem t05_spinor_half_split (k : Nat) :
    (2 : Nat) ^ (k - 1) + 2 ^ (k - 1) = 2 * 2 ^ (k - 1) :=
  (Nat.two_mul (2 ^ (k - 1))).symm

theorem t06_spinor_rank_pow (k : Nat) (hk : 1 ≤ k) :
    (2 : Nat) ^ k = 2 * 2 ^ (k - 1) := by
  have h : k = (k - 1) + 1 := (Nat.sub_add_cancel hk).symm
  rw [h, Nat.pow_succ', ← h]

theorem t07_chirality_decomp (k : Nat) (hk : 1 ≤ k) :
    (2 : Nat) ^ (k - 1) + 2 ^ (k - 1) = 2 ^ k := by
  rw [t05_spinor_half_split k, ← t06_spinor_rank_pow k hk]

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem t08_ch_k_factorial_pos (k : Nat) : 0 < fact k := by
  induction k with
  | zero => exact Nat.succ_pos 0
  | succ n ih => exact Nat.mul_pos (Nat.succ_pos n) ih

theorem t09_ahat_const_one : (1 : Int) * 24 = 24 := by rfl

theorem t10_ahat_c2_denom : (24 : Nat) * 240 = 5760 := by rfl

theorem t11_ahat_c4_coeff : (7 : Nat) * 168 = 1176 := by rfl

theorem t12_scalar_curvature_margin (sig eps : Int) (h : 4 * eps ≤ sig) :
    4 * sig - 8 * eps ≥ 2 * sig := by
  have h1 : 8 * eps ≤ 2 * sig := by
    calc 8 * eps = 2 * (4 * eps) := by rw [← Int.mul_assoc]; rfl
      _ ≤ 2 * sig := Int.mul_le_mul_of_nonneg_left h (by decide)
  have h2 : 2 * sig + 8 * eps ≤ 4 * sig := by
    calc 2 * sig + 8 * eps ≤ 2 * sig + 2 * sig := Int.add_le_add_left h1 (2 * sig)
      _ = 4 * sig := by rw [← Int.add_mul]; rfl
  exact Int.le_sub_right_of_add_le h2

theorem t13_two_operators_compare : (1 : Nat) + 1 = 2 := by rfl

theorem t14_lichnerowicz_factor : (4 : Nat) * 4 = 16 := by rfl

theorem t15_deck_equivariant_pair (a : Bool) : a = false ∨ a = true := by
  cases a <;> simp

theorem t16_k_area_dim_2 : 2 * 1 = 2 := by rfl

theorem t17_k_area_dim_4 : 2 * 2 = 4 := by rfl

theorem t18_pontryagin_deg_mult (j : Nat) : 4 * j = 2 * (2 * j) := by
  rw [← Nat.mul_assoc 2 2 j]

theorem t19_compact_domain_pos (i : Nat) : 0 < i + 1 :=
  Nat.succ_pos i

theorem t20_relative_pair_deg (k : Nat) : 2 * k + 0 = 2 * k :=
  Nat.add_zero (2 * k)

end GromovConj6aPscDirac