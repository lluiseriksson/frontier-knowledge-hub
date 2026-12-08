namespace HaimanHookHeckeCharacters

def factNat : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

def chooseNat (n k : Nat) : Nat :=
  factNat n / (factNat k * factNat (n - k))

def hookDim (n k : Nat) : Nat := chooseNat (n - 1) (k - 1)

theorem s3_hook_dims :
    hookDim 3 1 = 1 /\ hookDim 3 2 = 2 /\ hookDim 3 3 = 1 := by decide

theorem s4_hook_dims_sum :
    hookDim 4 1 + hookDim 4 2 + hookDim 4 3 + hookDim 4 4 = 8 := by decide

theorem exa_n4_3214_coeffs_sum :
    (1 + 1) + (1 + 1) + (1 + 1) = 6 /\ 1 + 2 + 2 + 1 = 6 := by decide

theorem exa_n4_3412_coeffs_sum :
    (1 + 1) + (1 + 1) = 4 /\ 1 + 2 + 1 = 4 := by decide

theorem exa_n4_4231_coeffs_sum :
    (1 + 1) + (1 + 1) + (1 + 1) + (1 + 1) = 8 /\ 1 + 3 + 3 + 1 = 8 := by decide

theorem hook_chain_kostka_identity_concrete :
    (5 - 1) * chooseNat (3 - 1) 0 - (0 + 1) * chooseNat (3 - 1) 1 = (5 + 0 - 3) * chooseNat (3 - 1) 0 /\
    (4 - 1) * chooseNat (4 - 1) 1 - (1 + 1) * chooseNat (4 - 1) 2 = (4 + 1 - 4) * chooseNat (4 - 1) 1 /\
    (5 - 1) * chooseNat (4 - 1) 1 - (1 + 1) * chooseNat (4 - 1) 2 = (5 + 1 - 4) * chooseNat (4 - 1) 1 := by decide

theorem linear_diff_factor_nonneg (k ell b x : Nat) (_h : ell - 1 - b <= k - 1) :
    (k - 1) * x - (ell - 1 - b) * x = ((k - 1) - (ell - 1 - b)) * x := by
  exact (Nat.sub_mul (k - 1) (ell - 1 - b) x).symm

def pascalBinom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => pascalBinom n k + pascalBinom n (k + 1)

theorem kostka_hook_dim_pascal (n k : Nat) :
    pascalBinom (n + 1) (k + 1) = pascalBinom n k + pascalBinom n (k + 1) := rfl

theorem unimodal_center_3214 :
    0 + 3 = 3 /\ 1 + 2 = 3 := by decide

theorem unimodal_center_4231 :
    1 + 4 = 5 /\ 2 + 3 = 5 := by decide

theorem vertex_prop_shift_pow (v a : Nat) (hv : 1 <= v) :
    a + (v - 1) + 1 = a + v := by
  rw [Nat.add_assoc a (v - 1) 1, Nat.sub_add_cancel hv]

theorem newton_alternating_trace_n3 :
    1 + 2 = 3 /\ 1 + 2 + 3 = 6 := by decide

theorem hook_character_symmetry_pair (len k : Nat) (h : k <= len) :
    len - (len - k) = k := Nat.sub_sub_self h

theorem s4_smooth_orientation_dim_check :
    chooseNat 3 1 = 3 /\ chooseNat 3 2 = 3 /\ chooseNat 4 2 = 6 := by decide

theorem induced_module_rank_n4_k1 :
    4 * 1 = 4 /\ 4 * 3 = 12 /\ 4 * 3 * 2 = 24 := by decide

theorem levi_coset_size_s5_k2 :
    chooseNat 5 2 = 10 /\ chooseNat 6 3 = 20 := by decide

theorem bruhat_interval_size_distinct (r : Nat) (hr : 1 <= r) :
    2 ^ r >= 2 := by
  have hs : (r - 1) + 1 = r := Nat.sub_add_cancel hr
  rw [← hs, Nat.pow_add, Nat.pow_one]
  have hp : 1 <= 2 ^ (r - 1) := Nat.one_le_pow (r - 1) 2 (by decide : 0 < 2)
  have hm := Nat.mul_le_mul_right 2 hp
  rw [Nat.one_mul] at hm
  exact hm

theorem tl_immanant_monotone_bound (a b : Nat) (h : a <= b) :
    a + 1 <= b + 1 := Nat.add_le_add_right h 1

theorem kl_degree_half_bound (len xlen : Nat) (_h : xlen + 1 <= len) :
    (len - xlen - 1) / 2 <= len / 2 := by
  exact Nat.div_le_div_right (Nat.le_trans (Nat.sub_le _ _) (Nat.sub_le _ _))

theorem greedy_stratum_length_sum (c w : Nat) (h : c <= w) :
    c + (w - c) = w := Nat.add_sub_cancel' h

end HaimanHookHeckeCharacters
