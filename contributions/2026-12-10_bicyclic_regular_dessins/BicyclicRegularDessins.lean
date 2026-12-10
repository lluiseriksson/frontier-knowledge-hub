namespace BicyclicRegularDessins

theorem bipartite_dessin_edge_pow_add (e f : Nat) :
    2 ^ e * 2 ^ f = 2 ^ (e + f) :=
  (Nat.pow_add 2 e f).symm

private theorem add_le_mul_ge_two (a b : Nat) (ha : 2 <= a) (hb : 2 <= b) :
    a + b <= a * b := by
  induction b with
  | zero => exact False.elim (Nat.not_succ_le_zero 1 hb)
  | succ m ih =>
    match m with
    | 0 => exact False.elim (Nat.not_succ_le_zero 0 (Nat.le_of_succ_le_succ hb))
    | 1 =>
      have h1 : a + 2 <= a + a := Nat.add_le_add_left ha a
      rw [← Nat.mul_two] at h1
      exact h1
    | Nat.succ (Nat.succ k) =>
      have ihm := ih (Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le k)))
      have h1 : a + Nat.succ (Nat.succ (Nat.succ k)) = (a + Nat.succ (Nat.succ k)) + 1 := rfl
      have h2 : a * Nat.succ (Nat.succ (Nat.succ k)) = a * Nat.succ (Nat.succ k) + a :=
        Nat.mul_succ a (Nat.succ (Nat.succ k))
      rw [h1, h2]
      exact Nat.add_le_add ihm (Nat.le_trans (Nat.le_succ 1) ha)

theorem bipartite_vertices_le_edges (e f : Nat) (he : 2 <= e) (hf : 2 <= f) :
    2 ^ e + 2 ^ f <= 2 ^ e * 2 ^ f := by
  have h1 : 2 <= 2 ^ e := by
    match e with
    | 0 => exact False.elim (Nat.not_succ_le_zero 1 he)
    | 1 => exact False.elim (Nat.not_succ_le_zero 0 (Nat.le_of_succ_le_succ he))
    | Nat.succ (Nat.succ k) =>
      have hp : 2 ^ Nat.succ (Nat.succ k) = 2 ^ Nat.succ k * 2 := Nat.pow_succ 2 (Nat.succ k)
      rw [hp]
      have hpow := Nat.one_le_pow (Nat.succ k) 2 (Nat.zero_lt_succ 1)
      have hm := Nat.mul_le_mul_right 2 hpow
      simpa using hm
  have h2 : 2 <= 2 ^ f := by
    match f with
    | 0 => exact False.elim (Nat.not_succ_le_zero 1 hf)
    | 1 => exact False.elim (Nat.not_succ_le_zero 0 (Nat.le_of_succ_le_succ hf))
    | Nat.succ (Nat.succ k) =>
      have hp : 2 ^ Nat.succ (Nat.succ k) = 2 ^ Nat.succ k * 2 := Nat.pow_succ 2 (Nat.succ k)
      rw [hp]
      have hpow := Nat.one_le_pow (Nat.succ k) 2 (Nat.zero_lt_succ 1)
      have hm := Nat.mul_le_mul_right 2 hpow
      simpa using hm
  exact add_le_mul_ge_two (2 ^ e) (2 ^ f) h1 h2

theorem involution_central_midpoint (k : Nat) :
    (2 ^ k + 2 ^ k) = 2 ^ (k + 1) := by
  rw [← Nat.mul_two, ← Nat.pow_succ]

theorem commutator_index_two_order (vOrd : Nat) :
    (2 * vOrd) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left vOrd 2

theorem parity_quad_count_pow (m : Nat) :
    2 ^ (m + 1) * (2 ^ m * 2 ^ m * 2 ^ m) = 2 ^ (4 * m + 1) := by
  rw [← Nat.pow_add, ← Nat.pow_add, ← Nat.pow_add]
  have e : m + 1 + (m + m + m) = 4 * m + 1 := by
    rw [show (4 : Nat) = 1 + 1 + 1 + 1 by rfl, Nat.add_mul, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    ac_rfl
  rw [e]

theorem bicyclic_order_prod (m n : Nat) :
    2 ^ (n + m + 2) = 2 ^ n * 2 ^ m * 4 := by
  rw [Nat.pow_add, Nat.pow_add, show (2 : Nat) ^ 2 = 4 by rfl]

theorem automorphism_group_regular_match (e f aut : Nat)
    (h : aut = 2 ^ (e + f)) :
    aut = 2 ^ e * 2 ^ f := by
  rw [h, Nat.pow_add]

theorem dihedral_conjugation_inv (v : Int) :
    v + (-v) = 0 :=
  Int.add_right_neg v

theorem center_order_two_element (z : Int) (hz : z * z = 1) :
    z * z - 1 = 0 := by
  rw [hz, Int.sub_self]

theorem nonmetacyclic_rank_ge_two (r : Int) (h : 2 <= r) :
    1 < r :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem euler_char_dessin_genus (v e f g2 : Int)
    (h : v - e + f = 2 - g2) :
    v + f - e = 2 - g2 := by
  rw [← h, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem min_k22_dessin_edges : (2 ^ 2 : Nat) * 2 ^ 2 = 16 := rfl

theorem coset_decomp_index_step (g s i : Nat) (h : g = s * i) :
    s * i = g :=
  h.symm

theorem congruence_mod2_odd_step (i : Nat) :
    (i + 2) % 2 = i % 2 := by
  rw [← Nat.mul_one 2]
  exact Nat.add_mul_mod_self_left i 2 1

theorem alternating_parity_step (a b : Nat) (h : a = b) :
    (a + 1) % 2 = (b + 1) % 2 := by
  rw [h]

theorem isomorphism_aut_orbit_size (a1 a2 : Int) (h : a1 = a2) :
    a1 - a2 = 0 := by
  rw [h, Int.sub_self]

theorem subgroup_pow_order_pos (k : Nat) :
    1 <= 2 ^ k :=
  Nat.one_le_pow k 2 (Nat.zero_lt_succ 1)

theorem commutator_subgp_divides_group (g gp idx : Nat) (h : g = gp * idx) (hi : 1 <= idx) :
    gp <= g := by
  rw [h]
  calc
    gp = gp * 1 := (Nat.mul_one gp).symm
    _ <= gp * idx := Nat.mul_le_mul_left gp hi

theorem exponent_two_extension (n : Nat) :
    2 ^ (n + 1) = 2 ^ n * 2 :=
  Nat.pow_succ 2 n

theorem trivial_bipartite_four : (2 : Nat) * 2 = 4 := rfl

end BicyclicRegularDessins
