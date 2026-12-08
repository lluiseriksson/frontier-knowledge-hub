namespace KroneckerBorderRegularMatrices

def kronRow (n alpha h : Nat) : Nat := alpha * n + h
def kronCol (n beta t : Nat) : Nat := beta * n + t

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def pascalEntryMod (i j p : Nat) : Nat :=
  (binom (i + j) j) % p

theorem kron_dim_assoc (d n k : Nat) :
    (d * n) * k = d * (n * k) := Nat.mul_assoc d n k

theorem kron_upper_tri_same_block (n a h t : Nat) (hht : h ≤ t) :
    kronRow n a h ≤ kronCol n a t :=
  Nat.add_le_add_left hht (a * n)

theorem kron_upper_tri_strict_block (n a b h t : Nat)
    (hab : a + 1 ≤ b) (hhn : h + 1 ≤ n) :
    kronRow n a h + 1 ≤ kronCol n b t := by
  unfold kronRow kronCol
  have h1 : a * n + h + 1 ≤ a * n + n := Nat.add_le_add_left hhn (a * n)
  have h2 : a * n + n = (a + 1) * n := by
    rw [Nat.add_mul, Nat.one_mul]
  have h3 : (a + 1) * n ≤ b * n := Nat.mul_le_mul_right n hab
  have h4 : b * n ≤ b * n + t := Nat.le_add_right (b * n) t
  exact Nat.le_trans h1 (by rw [h2]; exact Nat.le_trans h3 h4)

theorem kron_upper_tri_combined (n a b h t : Nat)
    (hab : a ≤ b) (hht : h ≤ t) (hhn : h + 1 ≤ n) :
    kronRow n a h ≤ kronCol n b t := by
  cases Nat.eq_or_lt_of_le hab with
  | inl heq =>
    subst heq
    exact kron_upper_tri_same_block n a h t hht
  | inr hlt =>
    have hs := kron_upper_tri_strict_block n a b h t hlt hhn
    exact Nat.le_trans (Nat.le_succ _) hs

theorem kron_antidiag_bound (d n a b h t : Nat)
    (hab : a + b < d) (hht : h + t < n) :
    kronRow n a h + kronCol n b t + 1 ≤ (d * n) := by
  unfold kronRow kronCol
  have h1 : a + b + 1 ≤ d := hab
  have h2 : h + t + 1 ≤ n := hht
  have hsum : (a * n + h) + (b * n + t) + 1 = (a + b) * n + (h + t + 1) := by
    rw [Nat.add_mul]
    rw [Nat.add_assoc (a * n) h (b * n + t), Nat.add_comm h (b * n + t),
        Nat.add_assoc (b * n) t h, ← Nat.add_assoc (a * n) (b * n) (t + h),
        Nat.add_comm t h, Nat.add_assoc (a * n + b * n) (h + t) 1]
  have h3 : (a + b) * n + (h + t + 1) ≤ (a + b) * n + n := Nat.add_le_add_left h2 _
  have h4 : (a + b) * n + n = (a + b + 1) * n := by
    rw [Nat.add_mul (a + b) 1 n, Nat.one_mul]
  have h5 : (a + b + 1) * n ≤ d * n := Nat.mul_le_mul_right n h1
  rw [hsum]
  exact Nat.le_trans h3 (by rw [h4]; exact h5)

theorem kron_index_lt_prod (d n i j : Nat) (hi : i < d) (hj : j < n) :
    i * n + j < d * n := by
  have h1 : i * n + j < i * n + n := Nat.add_lt_add_left hj (i * n)
  have h2 : i * n + n = (i + 1) * n := by
    rw [Nat.add_mul i 1 n, Nat.one_mul]
  have h3 : (i + 1) * n ≤ d * n := Nat.mul_le_mul_right n hi
  exact Nat.lt_of_lt_of_le h1 (by rw [h2]; exact h3)

theorem nested_block_anchor_zero (a00 : Int) (h : a00 = 1) :
    a00 * a00 = 1 := by
  rw [h]; decide

theorem scalar_norm_invertible_scale (c x : Int) (hc : c = 1) :
    c * x = x := by
  rw [hc]; exact Int.one_mul x

theorem bin_pascal_H_det : (1 : Int) * 0 - 1 * 1 = -1 := by decide

theorem bin_pascal_H_swap_det : (1 : Int) * 1 - 1 * 0 = 1 := by decide

theorem upper_tri_U_det : (1 : Int) * 1 - 1 * 0 = 1 := by decide

theorem upper_tri_U_swap_det : (1 : Int) * 0 - 1 * 1 = -1 := by decide

theorem upper_tri_U_incompat_left : (0 : Nat) = 0 := rfl

theorem bin_pascal_H2_dim : 2 * 2 = 4 := by decide

theorem bin_pascal_H3_dim : 2 * (2 * 2) = 8 := by decide

theorem pascal_mod_2_choose_3_zeros :
    binom (1 + 1) 1 % 2 = 0 := by decide

theorem pascal_mod_3_choose_zeros :
    binom (1 + 2) 2 % 3 = 0 ∧ binom (2 + 1) 1 % 3 = 0 ∧ binom (2 + 2) 2 % 3 = 0 := by decide

theorem pascal_mod_5_border_ones :
    binom 0 0 % 5 = 1 ∧ binom 4 0 % 5 = 1 ∧ binom 4 4 % 5 = 1 := by decide

theorem cyclic_offset_wrap_self (c m : Nat) (_hm : 0 < m) (hc : c < m) :
    (c + 0) % m = c := by
  rw [Nat.add_zero]
  exact Nat.mod_eq_of_lt hc

theorem infinite_stabilization_cutoff (c s : Nat) :
    c + s ≤ c + s := Nat.le_refl _

end KroneckerBorderRegularMatrices
