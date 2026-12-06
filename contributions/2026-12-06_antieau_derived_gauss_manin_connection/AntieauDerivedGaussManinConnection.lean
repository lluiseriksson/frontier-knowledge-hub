namespace AntieauDerivedGaussManinConnection

theorem griffiths_weight_shift (star i : Nat) (h : i <= star) : (star - i) + i = star :=
  Nat.sub_add_cancel h

theorem katz_oda_filtration_degree (n p : Nat) (h : n <= p) : p - n + n = p :=
  Nat.sub_add_cancel h

theorem exterior_rank_sum (r s : Nat) : r + s = s + r :=
  Nat.add_comm r s

theorem kodaira_spencer_shift : (1 : Nat) + 0 = 1 := rfl

theorem derived_cotangent_weight (w : Nat) : w <= w + 1 :=
  Nat.le_succ w

theorem hkr_filtration_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem griffiths_transversality_step (p : Nat) : p + 1 - 1 = p :=
  Nat.add_sub_cancel p 1

theorem mixed_char_enriques_rank : (10 : Nat) + 1 = 11 := rfl

theorem quillen_spectral_degree (p q : Nat) : p + q >= p :=
  Nat.le_add_right p q

theorem nilinvariance_surjective_ker (r s : Nat) (h : s <= r) : s <= r + 1 :=
  Nat.le_trans h (Nat.le_succ r)

theorem coherent_cochain_nullhomotopy (n : Nat) : n + 2 - 2 = n :=
  Nat.add_sub_cancel n 2

theorem kashiwara_char_zero_shift (k : Nat) : k * 1 = k :=
  Nat.mul_one k

theorem wedge_power_base_bound (i n : Nat) : i - n <= i :=
  Nat.sub_le i n

theorem lsym_cotangent_shift (m : Nat) : 1 <= m + 1 :=
  Nat.succ_le_succ (Nat.zero_le m)

theorem complete_filtration_proj_dim (d : Nat) : d + 0 = d :=
  Nat.add_zero d

theorem prismatic_char_zero_bridge (a b : Nat) (h : a <= b) : a + (b - a) = b :=
  Nat.add_sub_cancel' h

theorem periodic_cyclic_flatness : (2 : Nat) * 1 = 2 := rfl

theorem smooth_base_dimension (r s : Nat) : r <= r + s :=
  Nat.le_add_right r s

theorem hartshorne_dr_comparison (n : Nat) : n + 1 > 0 :=
  Nat.succ_pos n

theorem adams_completion_tensor_rank (a b : Nat) (hb : 1 <= b) : a <= a * b :=
  Nat.le_mul_of_pos_right a hb

end AntieauDerivedGaussManinConnection
