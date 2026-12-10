namespace ZappaSzepCosets

theorem zappa_szep_left_assoc_id (a1 a2 a3 k1 k2 : Int) :
    (a1 + (k1 + a2)) + (k2 + a3) =
      a1 + (k1 + (a2 + (k2 + a3))) := by
  ac_rfl

theorem zappa_szep_right_unit_law (a k : Int) :
    (a + 0, k + 0) = (a, k) := by
  rw [Int.add_zero, Int.add_zero]

theorem zappa_szep_left_unit_law (a k : Int) :
    (0 + a, 0 + k) = (a, k) := by
  rw [Int.zero_add, Int.zero_add]

theorem finite_matched_pair_order (a k : Nat) (ha : 1 <= a) (hk : 1 <= k) :
    1 <= a * k :=
  Nat.mul_pos ha hk

theorem s3_c4_s4_order : (6 : Nat) * 4 = 24 := rfl

theorem cocycle_inversion_cancel (x y : Int) :
    (x + y) - y = x :=
  Int.add_sub_cancel x y

theorem coset_action_orbit_size (h g idx : Nat) (heq : g = h * idx) (hh : 1 <= h) :
    idx <= g := by
  rw [heq]
  calc
    idx = 1 * idx := (Nat.one_mul idx).symm
    _ <= h * idx := Nat.mul_le_mul_right idx hh

theorem mealy_automaton_state_prod (q s : Int)
    (hq : 0 <= q) (hs : 0 <= s) :
    0 <= q * s :=
  Int.mul_nonneg hq hs

theorem wreath_action_word_length (l1 l2 : Nat) :
    l1 + l2 = l2 + l1 :=
  Nat.add_comm l1 l2

theorem disjoint_subgroups_trivial_inter : (1 : Nat) * 1 = 1 := rfl

theorem zapax1_compat_composition (k a1 a2 : Int) :
    (k + a1) + a2 = k + (a1 + a2) :=
  Int.add_assoc k a1 a2

theorem zapax3_compat_composition (k1 k2 a : Int) :
    (k1 + k2) + a = k1 + (k2 + a) :=
  Int.add_assoc k1 k2 a

theorem covering_group_index_bound (c g : Int) (h : c <= g) :
    0 <= g - c :=
  Int.sub_nonneg_of_le h

theorem generator_count_add (nx ny : Nat) :
    nx + ny = ny + nx :=
  Nat.add_comm nx ny

theorem coset_rep_cancel_pair (g gInv : Int) (h : g + gInv = 0) :
    gInv + g = 0 := by
  rw [Int.add_comm, h]

theorem Schreier_coset_rank_pos (r : Int) (h : 1 <= r) :
    0 < r :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem semidirect_special_case_trivial_right (k1 k2 : Int) :
    k1 + k2 = k2 + k1 :=
  Int.add_comm k1 k2

theorem inversion_anti_homomorphism (a b : Int) :
    -(a + b) = -b + -a := by
  rw [Int.neg_add, Int.add_comm]

theorem torsion_free_index_bound (i1 i2 : Int) (h : i1 <= i2) :
    0 <= i2 - i1 :=
  Int.sub_nonneg_of_le h

theorem empty_word_identity : (0 : Nat) + 0 = 0 := rfl

end ZappaSzepCosets
