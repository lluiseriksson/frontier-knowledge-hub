namespace OreDegreeBipartiteColoring

theorem ore_quadratic_amgm_identity (th d : Int) :
    4 * (d * (th - d)) + (th - 2 * d) * (th - 2 * d) = th * th := by
  have h1 : d * (th - d) = d * th - d * d := Int.mul_sub d th d
  have h2 : 4 * (d * th - d * d) = 4 * (d * th) - 4 * (d * d) := Int.mul_sub 4 (d * th) (d * d)
  have hsq : (th - 2 * d) * (th - 2 * d) =
      th * th - 2 * (th * (2 * d)) + (2 * d) * (2 * d) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have h4 : th * (2 * d) = 2 * d * th := by ac_rfl
    have hc1 : -(2 * d * th) + -(th * (2 * d)) = -(2 * (th * (2 * d))) := by
      rw [← h4, ← Int.neg_add, ← Int.two_mul]
    have har :
        (th * th + -(th * (2 * d))) + (-(2 * d * th) + 2 * d * (2 * d)) =
        th * th + (-(2 * d * th) + -(th * (2 * d))) + 2 * d * (2 * d) := by ac_rfl
    rw [har, hc1]
  have hc4 : (2 * d) * (2 * d) = 4 * (d * d) := by
    have p : (2 * d) * (2 * d) = (2 * 2) * (d * d) := by ac_rfl
    rw [p]
    rfl
  have hc4b : 2 * (th * (2 * d)) = 4 * (d * th) := by
    have p : 2 * (th * (2 * d)) = (2 * 2) * (d * th) := by ac_rfl
    rw [p]
    rfl
  rw [h1, h2, hsq, hc4, hc4b]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z1 : 4 * (d * th) + -(4 * (d * th)) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : -(4 * (d * d)) + 4 * (d * d) = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (4 * (d * th) + -(4 * (d * d))) + (th * th + -(4 * (d * th)) + 4 * (d * d)) =
      th * th + (4 * (d * th) + -(4 * (d * th))) + (-(4 * (d * d)) + 4 * (d * d)) := by ac_rfl
  rw [har, z1, z2, Int.add_zero, Int.add_zero]

theorem ore_quadratic_bound (th d : Int) :
    4 * (d * (th - d)) <= th * th := by
  have hsq : 0 <= (th - 2 * d) * (th - 2 * d) := by
    match Int.le_total 0 (th - 2 * d) with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have hle : 4 * (d * (th - d)) <= 4 * (d * (th - d)) + (th - 2 * d) * (th - 2 * d) :=
    Int.le_add_of_nonneg_right hsq
  rw [ore_quadratic_amgm_identity] at hle
  exact hle

theorem ore_neighbor_sum_cap (dx th : Int) :
    dx * (th - dx) = dx * th - dx * dx :=
  Int.mul_sub dx th dx

theorem complete_bipartite_four_times_even (a : Nat) :
    4 * (a * a) = (2 * a) * (2 * a) := by
  have h : (2 * a) * (2 * a) = (2 * 2) * (a * a) := by ac_rfl
  rw [h]

theorem complete_bipartite_odd_sharp (a : Nat) :
    4 * (a * (a + 1)) + 1 = (2 * a + 1) * (2 * a + 1) := by
  have hr : (2 * a + 1) * (2 * a + 1) = (2 * a) * (2 * a) + 2 * (2 * a) + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.one_mul]
    have h1 : (2 * a) * (2 * a) + (2 * a) + ((2 * a) + 1) = (2 * a) * (2 * a) + ((2 * a) + (2 * a)) + 1 := by ac_rfl
    rw [h1, ← Nat.two_mul]
  have hl : 4 * (a * (a + 1)) + 1 = (2 * a) * (2 * a) + 2 * (2 * a) + 1 := by
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_add]
    have h4a : 4 * (a * a) = (2 * a) * (2 * a) := complete_bipartite_four_times_even a
    have h4b : 4 * a = 2 * (2 * a) := by
      have p : 2 * (2 * a) = (2 * 2) * a := by ac_rfl
      rw [p]
    rw [h4a, h4b]
  rw [hl, hr]

theorem column_palette_monotone (p1 p2 : Nat) (h : p1 <= p2) :
    p1 <= p2 + 1 :=
  Nat.le_trans h (Nat.le_succ p2)

theorem c6_strong_index_below_bound : (3 : Nat) < 4 := Nat.le_refl 4

theorem k34_strong_edge_count : (3 : Nat) * 4 = 12 := rfl

theorem ore_degree_symm (du dv : Nat) :
    du + dv = dv + du :=
  Nat.add_comm du dv

theorem fractional_load_le_palette (chi wa : Int) (h : chi <= wa) :
    0 <= wa - chi :=
  Int.sub_nonneg_of_le h

theorem matching_weight_cancel_check (d : Nat) (hd : 0 < d) :
    d * 1 = d := by
  have _hd := hd
  exact Nat.mul_one d

theorem neighbor_degree_bounded (db du th : Nat) (h : du + db <= th) :
    db <= th - du := by
  have h1 := Nat.sub_le_sub_right h du
  rw [Nat.add_comm du db, Nat.add_sub_cancel] at h1
  exact h1

theorem s113_free_threshold : (1 : Nat) + 1 + 3 = 5 := rfl

theorem bipartite_part_sum (na nb : Nat) :
    na + nb = nb + na :=
  Nat.add_comm na nb

theorem edge_count_nonneg (e : Nat) :
    0 <= e :=
  Nat.zero_le e

theorem palette_size_pos (w : Nat) :
    0 < w + 1 :=
  Nat.succ_pos w

theorem chromatic_deficit_nonneg (ub lb : Int) (h : lb <= ub) :
    0 <= ub - lb :=
  Int.sub_nonneg_of_le h

theorem column_order_step (i : Nat) :
    i < i + 1 :=
  Nat.lt_succ_self i

theorem induced_matching_card_pos (m : Nat) (h : 0 < m) :
    0 < m + m :=
  Nat.add_pos_left h m

theorem ore_degree_endpoint_pos (du dv : Nat) (hu : 0 < du) :
    0 < du + dv :=
  Nat.add_pos_left hu dv

end OreDegreeBipartiteColoring
