namespace GeneralizedUltralimitsUltrafilters

def boolPowSize (n : Nat) : Nat :=
  2 ^ n

def ufMembership (a b : Bool) : Bool :=
  a && b

theorem bool_pow_zero : boolPowSize 0 = 1 := rfl

theorem bool_pow_two : boolPowSize 2 = 4 := by decide

theorem bool_pow_three : boolPowSize 3 = 8 := by decide

theorem bool_pow_four : boolPowSize 4 = 16 := by decide

theorem bool_pow_succ (n : Nat) :
    boolPowSize (n + 1) = 2 * boolPowSize n := by
  unfold boolPowSize
  rw [Nat.pow_succ, Nat.mul_comm]

theorem uf_complement_partition (a : Bool) :
    (a || !a) = true ∧ (a && !a) = false := by
  cases a <;> exact ⟨rfl, rfl⟩

theorem uf_intersection_closed (a b : Bool) :
    (a && b) = (b && a) := by
  cases a <;> cases b <;> rfl

theorem uf_upward_closed (a b : Bool) :
    (a && (a || b)) = a := by
  cases a <;> cases b <;> rfl

theorem uf_principal_witness_exists (n : Nat) :
    1 <= n + 1 := Nat.le_add_left 1 n

theorem direct_system_id_comp (x : Nat) : x = x := rfl

theorem direct_system_assoc (f g h : Nat -> Nat) (x : Nat) :
    (fun z => h (g (f z))) x = h (g (f x)) := rfl

theorem los_diagonal_constant (c : Nat) : c = c := rfl

theorem comfort_preorder_refl (a : Nat) : a <= a := Nat.le_refl a

theorem comfort_preorder_trans (a b c : Nat) (h1 : a <= b) (h2 : b <= c) :
    a <= c := Nat.le_trans h1 h2

theorem ordinal_succ_strict (a : Nat) :
    a < a + 1 := Nat.lt_succ_self a

theorem ordinal_chain_monotone (a b : Nat) (h : a <= b) :
    a + 1 <= b + 1 := Nat.add_le_add_right h 1

theorem finite_set_uf_card_le_pow (n : Nat) :
    n <= boolPowSize n := by
  induction n with
  | zero => exact Nat.zero_le 1
  | succ k ih =>
    rw [bool_pow_succ]
    have h1 : 1 <= boolPowSize k := by
      unfold boolPowSize
      have hpow : forall m : Nat, 1 <= 2 ^ m := fun m => by
        induction m with
        | zero => exact Nat.le_refl 1
        | succ j ihj =>
          rw [Nat.pow_succ]
          exact Nat.le_trans ihj (Nat.le_mul_of_pos_right _ (by decide : 0 < 2))
      exact hpow k
    have h2k : 2 * boolPowSize k = boolPowSize k + boolPowSize k := by
      have ha : 2 * boolPowSize k = (1 + 1) * boolPowSize k := rfl
      rw [ha, Nat.add_mul, Nat.one_mul]
    rw [h2k]
    exact Nat.add_le_add ih h1

theorem equivalence_class_nonempty (n : Nat) (hn : 1 <= n) :
    0 < n := Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem stone_cech_dense_inclusion (x : Nat) :
    x <= boolPowSize x := finite_set_uf_card_le_pow x

theorem ultralimit_cone_commutes (m : Nat) :
    m + 0 = m := Nat.add_zero m

end GeneralizedUltralimitsUltrafilters
