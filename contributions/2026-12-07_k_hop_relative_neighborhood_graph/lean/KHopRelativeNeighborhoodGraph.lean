namespace KHopRelativeNeighborhoodGraph

def dInfSq (dx dy : Nat) : Nat :=
  max (dx * dx) (dy * dy)

def d2Sq (dx dy : Nat) : Nat :=
  dx * dx + dy * dy

def d1Sq (dx dy : Nat) : Nat :=
  (dx + dy) * (dx + dy)

def kpxCeilHalf (k : Nat) : Nat :=
  (k + 1) / 2

def persistenceHops (m : Nat) : Nat :=
  3 * m - 1

theorem d2_sq_symm (dx dy : Nat) :
    d2Sq dx dy = d2Sq dy dx := by
  unfold d2Sq
  exact Nat.add_comm (dx * dx) (dy * dy)

theorem d1_sq_symm (dx dy : Nat) :
    d1Sq dx dy = d1Sq dy dx := by
  unfold d1Sq
  rw [Nat.add_comm dx dy]

theorem d1_sq_expand (dx dy : Nat) :
    d1Sq dx dy = dx * dx + 2 * dx * dy + dy * dy := by
  unfold d1Sq
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm dy dx]
  have h1 : dx * dy + dx * dy = 2 * dx * dy := by
    have ha : 2 * dx = (1 + 1) * dx := rfl
    rw [ha, Nat.add_mul, Nat.one_mul, Nat.add_mul]
  rw [Nat.add_assoc (dx * dx) (dx * dy) (dx * dy + dy * dy),
      ← Nat.add_assoc (dx * dy) (dx * dy) (dy * dy), h1,
      ← Nat.add_assoc (dx * dx) (2 * dx * dy) (dy * dy)]

theorem d2_sq_le_d1_sq (dx dy : Nat) :
    d2Sq dx dy <= d1Sq dx dy := by
  rw [d1_sq_expand]
  unfold d2Sq
  rw [Nat.add_assoc (dx * dx) (2 * dx * dy) (dy * dy),
      Nat.add_comm (2 * dx * dy) (dy * dy),
      ← Nat.add_assoc (dx * dx) (dy * dy) (2 * dx * dy)]
  exact Nat.le_add_right (dx * dx + dy * dy) (2 * dx * dy)

theorem d_inf_sq_le_d2_sq (dx dy : Nat) :
    dInfSq dx dy <= d2Sq dx dy := by
  unfold dInfSq d2Sq
  exact Nat.max_le.mpr ⟨Nat.le_add_right (dx * dx) (dy * dy), Nat.le_add_left (dy * dy) (dx * dx)⟩

theorem d2_sq_le_two_d_inf_sq (dx dy : Nat) :
    d2Sq dx dy <= 2 * dInfSq dx dy := by
  unfold dInfSq d2Sq
  have hsum : dx * dx + dy * dy <= max (dx * dx) (dy * dy) + max (dx * dx) (dy * dy) :=
    Nat.add_le_add (Nat.le_max_left (dx * dx) (dy * dy)) (Nat.le_max_right (dx * dx) (dy * dy))
  have h2 : max (dx * dx) (dy * dy) + max (dx * dx) (dy * dy) = 2 * max (dx * dx) (dy * dy) := by
    have ha : 2 * max (dx * dx) (dy * dy) = (1 + 1) * max (dx * dx) (dy * dy) := rfl
    rw [ha, Nat.add_mul, Nat.one_mul]
  exact Nat.le_trans hsum (Nat.le_of_eq h2)

theorem d1_sq_le_four_d_inf_sq (dx dy : Nat) :
    d1Sq dx dy <= 4 * dInfSq dx dy := by
  unfold dInfSq d1Sq
  have h4 : forall a : Nat, (a + a) * (a + a) = 4 * (a * a) := fun a => by
    have ha : a + a = 2 * a := by
      have hb : 2 * a = (1 + 1) * a := rfl
      rw [hb, Nat.add_mul, Nat.one_mul]
    rw [ha, Nat.mul_assoc 2 a (2 * a), Nat.mul_comm a (2 * a), Nat.mul_assoc 2 a a,
        ← Nat.mul_assoc 2 2 (a * a)]
  cases Nat.le_total dx dy with
  | inl h =>
    have hle : dx + dy <= dy + dy := Nat.add_le_add_right h dy
    have hmul : (dx + dy) * (dx + dy) <= 4 * (dy * dy) := by
      rw [← h4 dy]
      exact Nat.mul_le_mul hle hle
    exact Nat.le_trans hmul (Nat.mul_le_mul_left 4 (Nat.le_max_right (dx * dx) (dy * dy)))
  | inr h =>
    have hle : dx + dy <= dx + dx := Nat.add_le_add_left h dx
    have hmul : (dx + dy) * (dx + dy) <= 4 * (dx * dx) := by
      rw [← h4 dx]
      exact Nat.mul_le_mul hle hle
    exact Nat.le_trans hmul (Nat.mul_le_mul_left 4 (Nat.le_max_left (dx * dx) (dy * dy)))

theorem d_inf_zero_left (dy : Nat) :
    dInfSq 0 dy = dy * dy := by
  unfold dInfSq
  exact Nat.max_eq_right (Nat.zero_le (dy * dy))

theorem d_inf_diag (d : Nat) :
    dInfSq d d = d * d := by
  unfold dInfSq
  exact Nat.max_self (d * d)

theorem kpx_ceil_half_three :
    kpxCeilHalf 3 = 2 := by decide

theorem kpx_ceil_half_four :
    kpxCeilHalf 4 = 2 := by decide

theorem kpx_ceil_half_five :
    kpxCeilHalf 5 = 3 := by decide

theorem kpx_ceil_half_monotone (k1 k2 : Nat) (h : k1 <= k2) :
    kpxCeilHalf k1 <= kpxCeilHalf k2 := by
  unfold kpxCeilHalf
  exact Nat.div_le_div_right (Nat.add_le_add_right h 1)

theorem persistence_hops_m1 :
    persistenceHops 1 = 2 := by decide

theorem persistence_hops_m2 :
    persistenceHops 2 = 5 := by decide

theorem persistence_hops_ge_two (m : Nat) (hm : 1 <= m) :
    2 <= persistenceHops m := by
  unfold persistenceHops
  have h3m : 3 <= 3 * m := by
    have ha : 3 * 1 <= 3 * m := Nat.mul_le_mul_left 3 hm
    rwa [Nat.mul_one] at ha
  exact Nat.le_sub_of_add_le h3m

theorem persistence_hops_step (m : Nat) (hm : 1 <= m) :
    persistenceHops (m + 1) = persistenceHops m + 3 := by
  unfold persistenceHops
  have hm3 : 3 * (m + 1) = 3 * m + 3 := Nat.mul_add 3 m 1
  have hge : 1 <= 3 * m := by
    have ha : 3 * 1 <= 3 * m := Nat.mul_le_mul_left 3 hm
    rw [Nat.mul_one] at ha
    exact Nat.le_trans (by decide : 1 <= 3) ha
  rw [hm3, Nat.sub_add_comm hge]

theorem emst_edges_tree_count (n : Nat) (hn : 1 <= n) :
    n - 1 < n :=
  Nat.sub_lt (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn) (by decide : 0 < 1)

theorem three_hop_witness_sample_l2 :
    1 * 1 + 1 * 1 < 10 * 10 := by decide

theorem kpx_three_hop_factor_sample :
    3 * 1 <= 1 + 2 * 1 := by decide

end KHopRelativeNeighborhoodGraph
