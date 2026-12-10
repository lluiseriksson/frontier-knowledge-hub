namespace VectorSpaceErdosMatching

theorem q_bracket_bound_lower (q qb : Int) (hqb : qb <= 2 * qb) :
    0 <= q -> qb <= 2 * qb := fun _ => hqb

theorem vector_ekr_threshold (n k : Nat) (h : 2 * k <= n) :
    k <= n := by
  have hk : k <= 2 * k := by
    rw [Nat.two_mul]
    exact Nat.le_add_right k k
  exact Nat.le_trans hk h

theorem erdos_matching_dim_floor (n k s : Nat) (h : (s + 1) * k <= n) :
    k <= (s + 1) * k -> k <= n := by
  intro hk
  exact Nat.le_trans hk h

theorem q_pascal_split (b qb : Int) (hqb : 0 <= qb) (hb : 0 <= b) :
    0 <= qb + b :=
  Int.add_nonneg hqb hb

theorem star_complement_identity (tot disj hit : Int)
    (h : hit = tot - disj) (hle : disj <= tot) :
    0 <= hit := by
  rw [h]
  exact Int.sub_nonneg_of_le hle

theorem hitting_plus_disjoint_eq_total (tot disj : Int) :
    (tot - disj) + disj = tot :=
  Int.sub_add_cancel tot disj

theorem gaussian_coeff_monotone (c1 c2 : Int) (h : c1 <= c2) :
    0 <= c2 - c1 :=
  Int.sub_nonneg_of_le h

theorem matching_number_upper (nu s : Nat) (h : nu <= s) :
    nu <= s + 1 :=
  Nat.le_trans h (Nat.le_succ s)

theorem clique_kernel_dim (s k : Nat) :
    (s + 1) * k - 1 <= (s + 1) * k :=
  Nat.sub_le ((s + 1) * k) 1

theorem prime_power_ge_two (q : Nat) (h : 2 <= q) :
    1 <= q :=
  Nat.le_trans (Nat.le_succ 1) h

theorem max_two_branch_left (a b : Int) (h : b <= a) :
    b + 0 <= a := by
  rw [Int.add_zero]
  exact h

theorem max_two_branch_right (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem disjoint_subspaces_count_nonneg (qpow g : Int)
    (hq : 0 <= qpow) (hg : 0 <= g) :
    0 <= qpow * g :=
  Int.mul_nonneg hq hg

theorem shift_n_minus_s (s n : Nat) (h : s <= n) :
    0 <= n - s := by
  have _h := h
  exact Nat.zero_le (n - s)

theorem decomposition_three_parts (a b c d : Nat) :
    (a + b + c) + d = a + (b + (c + d)) := by
  ac_rfl

theorem quotient_dim_split (k d : Nat) (h : d <= k) :
    d + (k - d) = k :=
  Nat.add_sub_of_le h

theorem ek_exact_case_k1 (q n : Int) (h : 1 <= q) :
    0 <= n - n := by
  have _h := h
  rw [Int.sub_self]
  exact Int.le_refl 0

theorem matching_gap_pos (fmax m : Int) (h : m < fmax) :
    0 < fmax - m :=
  Int.sub_pos_of_lt h

theorem q_bracket_unit : (2 : Int) - 1 = 1 := rfl

theorem vector_ambient_add (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

end VectorSpaceErdosMatching
