namespace RestrictedLieSimpleModules

theorem p_map_scalar_homogeneous (p a : Int) :
    0 <= p - 1 -> 0 <= a * a := by
  intro _h
  match Int.le_total 0 a with
  | Or.inl ha => exact Int.mul_nonneg ha ha
  | Or.inr ha =>
    have hn := Int.neg_nonneg_of_nonpos ha
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem morita_dimension_shift (dq dl du df : Nat)
    (h1 : du <= dq) (heq : dq - du = dl - df) :
    du + (dl - df) = dq := by
  rw [← heq]
  exact Nat.add_sub_of_le h1

theorem central_char_nilpotent_zero (z chi : Int) (h : z = chi) :
    z - chi = 0 := by
  rw [h, Int.sub_self]

theorem orthogonal_perp_dim_complement (dx dn dimv : Nat)
    (h : dx + dn = dimv) :
    dimv - dx = dn := by
  rw [← h, Nat.add_comm dx dn, Nat.add_sub_cancel]

theorem modular_kac_weisfeiler_factor (p d : Nat) (hp : 1 <= p) :
    1 <= p * (d + 1 - d) := by
  have hd : d + 1 - d = 1 := by rw [Nat.add_comm d 1, Nat.add_sub_cancel]
  rw [hd, Nat.mul_one]
  exact hp

theorem ideal_nilradical_containment (j n m : Nat) (h1 : j <= n) (h2 : n <= m) :
    j <= m :=
  Nat.le_trans h1 h2

theorem simple_module_p_power_pos (p : Nat) (hp : 2 <= p) :
    0 < p :=
  Nat.lt_of_lt_of_le (Nat.succ_pos 1) hp

theorem jacobson_commutator_antisymm (a b : Int) :
    (a * b - b * a) = 0 := by
  rw [Int.mul_comm, Int.sub_self]

theorem stabilizer_subalgebra_le (ds dq : Nat) (h : ds <= dq) :
    0 <= dq - ds := by
  have _h := h
  exact Nat.zero_le (dq - ds)

theorem center_module_dim_add (d1 d2 : Nat) :
    d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem semilinear_shift_preserved (p1 p2 s : Int) :
    (p1 + s) - (p2 + s) = p1 - p2 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have hs : s + -s = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have heq : (p1 + s) + (-p2 + -s) = (p1 + -p2) + (s + -s) := by ac_rfl
  rw [heq, hs, Int.add_zero]

theorem ad_power_step_count (i p : Nat) (h : i < p) :
    i + 1 <= p :=
  h

theorem polarization_index_order (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem irreps_disjoint_union_sum (k1 k2 : Nat) :
    k1 <= k1 + k2 :=
  Nat.le_add_right k1 k2

theorem reduced_enveloping_fin_dim (d : Nat) :
    0 < d + 1 :=
  Nat.succ_pos d

theorem annihilator_ideal_zero_diff (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem p_semilinear_difference_zero (z : Int) :
    z * 0 = 0 :=
  Int.mul_zero z

theorem bijection_simple_counts (c1 c2 : Nat) (h : c1 = c2) :
    c2 = c1 :=
  h.symm

theorem finite_field_char_two : (1 : Int) + 1 = 2 := rfl

theorem frobenius_exponent_step (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

end RestrictedLieSimpleModules
