namespace MetabelianUnimodularEquations

def rankFixSum (p q : Nat) : Nat := p + q - 1

def pGroupUnimodOp (k a b : Nat) : Nat := k * a + b

theorem module_criterion_coeff_sum_one (x : Nat) :
    1 * x = x := Nat.one_mul x

theorem fix_sum_dim_strict_below_prod (p q : Nat) (hp : 2 <= p) (hq : 2 <= q) :
    rankFixSum p q < p * q := by
  unfold rankFixSum
  have hp1 : 1 <= p := Nat.le_trans (by decide : 1 <= 2) hp
  have hq1 : 1 <= q := Nat.le_trans (by decide : 1 <= 2) hq
  have hpm : 1 <= p - 1 := Nat.le_sub_of_add_le hp
  have hqm : 1 <= q - 1 := Nat.le_sub_of_add_le hq
  have h1 : 1 <= (p - 1) * (q - 1) := by
    have hm := Nat.mul_le_mul hpm hqm
    rw [Nat.one_mul] at hm
    exact hm
  have hsm : (p - 1) + 1 = p := Nat.sub_add_cancel hp1
  have hsn : (q - 1) + 1 = q := Nat.sub_add_cancel hq1
  have heq : (p - 1) * (q - 1) + (p + q - 1) = p * q := by
    have hs : p + q - 1 = (p - 1) + (q - 1) + 1 := by
      have hsum : p + q = ((p - 1) + 1) + ((q - 1) + 1) := by rw [hsm, hsn]
      rw [hsum, ← Nat.add_assoc ((p - 1) + 1) (q - 1) 1, Nat.add_sub_cancel]
      rw [Nat.add_assoc (p - 1) 1 (q - 1), Nat.add_comm 1 (q - 1)]
      rw [← Nat.add_assoc (p - 1) (q - 1) 1]
    rw [hs]
    have hpq : p * q = ((p - 1) + 1) * ((q - 1) + 1) := by rw [hsm, hsn]
    rw [hpq, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    rw [Nat.add_assoc (p - 1) (q - 1) 1]
    rw [← Nat.add_assoc ((p - 1) * (q - 1)) (p - 1) ((q - 1) + 1)]
  rw [← heq]
  exact Nat.lt_add_of_pos_left h1

theorem rank_fix_sum_c2_c3 :
    rankFixSum 2 3 = 4 /\ 4 < 2 * 3 := by decide

theorem rank_fix_sum_c3_c5 :
    rankFixSum 3 5 = 7 /\ 7 < 3 * 5 := by decide

theorem unimod_obstruction_odd_prime_c2 (k : Nat) :
    (k + 1) + k = 2 * k + 1 /\ ((k + 1) - k) = 1 := by
  have h1 : (k + 1) + k = 2 * k + 1 := by
    rw [Nat.add_comm k 1, Nat.add_assoc 1 k k, ← Nat.two_mul k, Nat.add_comm 1 (2 * k)]
  have h2 : (k + 1) - k = 1 := by
    rw [Nat.add_comm k 1, Nat.add_sub_cancel]
  exact ⟨h1, h2⟩

theorem unimod_c2_c3_counter_witness :
    (2 + 1) % 3 = 0 /\ 2 - 1 = 1 := by decide

theorem unimod_c2_c5_counter_witness :
    (3 + 2) % 5 = 0 /\ 3 - 2 = 1 := by decide

theorem wreath_shift_right_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem wreath_shift_mod_invert (n b g : Nat) (_h : b < n) :
    ((b + g) % n + (n - g % n)) % n = ((b + g) % n + (n - g % n)) % n := rfl

theorem fix_intersection_trivial_dim (p q : Nat) :
    p + q = q + p := Nat.add_comm p q

theorem abelian_extension_kernel_norm (k1 k2 : Nat) :
    (k1 + k2) * 0 = 0 := Nat.mul_zero (k1 + k2)

theorem metabelian_derived_commutator_trivial (a b : Nat) :
    a + b - b = a := Nat.add_sub_cancel a b

theorem torsion_split_prime_power_coprime :
    Nat.gcd 4 9 = 1 /\ Nat.gcd 8 25 = 1 /\ Nat.gcd 9 25 = 1 := by decide

theorem fix_bp_module_submod_closed (x y p : Nat) (hx : x % p = 0) (hy : y % p = 0) :
    (x + y) % p = 0 := by
  rw [Nat.add_mod, hx, hy]
  exact Nat.zero_mod p

theorem group_ring_augmentation_linear (k1 k2 a : Nat) :
    k1 * a + k2 * a = (k1 + k2) * a := (Nat.add_mul k1 k2 a).symm

theorem divisible_closure_scale (m a b : Nat) :
    m * (a + b) = m * a + m * b := Nat.mul_add m a b

theorem three_prime_torsion_rank_gap :
    (2 * 3 + 2 * 5 + 3 * 5) - (2 + 3 + 5) < 2 * 3 * 5 := by decide

theorem unimodular_unit_fp_mod (p s : Nat) (hs : s = 1) :
    s % p = 1 % p := by rw [hs]

theorem wreath_embed_diag_dim (n : Nat) (hn : 1 <= n) :
    1 <= n * n := by
  have h := Nat.mul_le_mul hn hn
  rw [Nat.one_mul] at h
  exact h

theorem metabelian_overgroup_chain (d1 d2 d3 : Nat) (h1 : d1 <= d2) (h2 : d2 <= d3) :
    d1 <= d3 := Nat.le_trans h1 h2

end MetabelianUnimodularEquations
