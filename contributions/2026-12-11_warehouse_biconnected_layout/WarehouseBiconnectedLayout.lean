namespace WarehouseBiconnectedLayout

theorem tile_partition_unit (w e s p : Int) (h : w + e + s + p = 1) :
    w + e + p = 1 - s := by
  rw [← h, Int.sub_eq_add_neg]
  have z : s + -s = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : w + e + s + p + -s = (w + e + p) + (s + -s) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem edge_milp_le_left (su sv : Int) (hu : su <= 1) (hv : 0 <= sv) :
    (1 - su) * (1 - sv) <= 1 - su := by
  have h1u : 0 <= 1 - su := Int.sub_nonneg.mpr hu
  have h1v : 1 - sv <= 1 := by
    have hsub := Int.sub_le_sub_left hv 1
    rw [Int.sub_zero] at hsub
    exact hsub
  have hm := Int.mul_le_mul_of_nonneg_left h1v h1u
  rw [Int.mul_one] at hm
  exact hm

theorem edge_milp_le_right (su sv : Int) (hu : 0 <= su) (hv : sv <= 1) :
    (1 - su) * (1 - sv) <= 1 - sv := by
  have h1v : 0 <= 1 - sv := Int.sub_nonneg.mpr hv
  have h1u : 1 - su <= 1 := by
    have hsub := Int.sub_le_sub_left hu 1
    rw [Int.sub_zero] at hsub
    exact hsub
  have hm := Int.mul_le_mul_of_nonneg_right h1u h1v
  rw [Int.one_mul] at hm
  exact hm

theorem edge_milp_lower_bound (su sv : Int) (hu : 0 <= su) (hv : 0 <= sv) :
    1 - su - sv <= (1 - su) * (1 - sv) := by
  have hprod : (1 - su) * (1 - sv) = (1 - su - sv) + su * sv := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hprod]
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hu hv)

theorem edge_milp_00 : (1 - 0 : Nat) * (1 - 0) = 1 := rfl

theorem edge_milp_01 : (1 - 0 : Nat) * (1 - 1) = 0 := rfl

theorem edge_milp_10 : (1 - 1 : Nat) * (1 - 0) = 0 := rfl

theorem edge_milp_11 : (1 - 1 : Nat) * (1 - 1) = 0 := rfl

theorem undirected_edge_symm (xuv xvu xundir : Int) (h : xuv + xvu = xundir) :
    xvu + xuv = xundir := by rw [Int.add_comm xvu xuv, h]

theorem flow_conservation_telescopes_two (d1 d2 f01 f12 f21 : Int)
    (h1 : d1 + f12 = f01 + f21) (h2 : d2 + f21 = f12) :
    d1 + d2 = f01 := by
  have hsum : (d1 + f12) + (d2 + f21) = (f01 + f21) + f12 := by rw [h1, h2]
  have hl : (d1 + d2) + (f12 + f21) = (d1 + f12) + (d2 + f21) := by ac_rfl
  have hr : f01 + (f12 + f21) = (f01 + f21) + f12 := by ac_rfl
  rw [← hl, ← hr] at hsum
  rw [Int.add_comm (d1 + d2) (f12 + f21), Int.add_comm f01 (f12 + f21)] at hsum
  exact Int.add_left_cancel hsum

theorem root_flow_nonneg (k : Nat) :
    0 <= k - 1 := Nat.zero_le (k - 1)

theorem red_blue_root_flow_equal (k : Int) :
    (k - 1) + (k - 1) = 2 * (k - 1) := (Int.two_mul (k - 1)).symm

theorem flow_capacity_big_m_bound (f big_m x : Int)
    (hx : x <= 1) (hm : 0 <= big_m) (hf : f <= big_m * x) :
    f <= big_m := by
  have hbx : big_m * x <= big_m * 1 := Int.mul_le_mul_of_nonneg_left hx hm
  rw [Int.mul_one] at hbx
  exact Int.le_trans hf hbx

theorem storage_capacity_band_valid : (9 : Nat) <= 11 := Nat.le_add_right 9 2

theorem pareto_nondominated_tradeoff (tp1 tp2 ns1 ns2 : Int)
    (ht : tp2 < tp1) (hn : ns1 < ns2) :
    0 < tp1 - tp2 ∧ 0 < ns2 - ns1 :=
  And.intro (Int.sub_pos.mpr ht) (Int.sub_pos.mpr hn)

theorem workstation_count_conserved (w1 w0 : Int) (h : w1 = w0) :
    w1 - w0 = 0 := by rw [h, Int.sub_self]

theorem displacement_l1_zero_fixed (x : Int) : x - x = 0 := Int.sub_self x

theorem shelf_adjacency_witness_pos (sum_e : Nat) (h : 1 <= sum_e) :
    0 < sum_e := Nat.lt_of_lt_of_le (Nat.succ_pos 0) h

theorem bidirectional_flow_nonneg (fr fb : Int) (hr : 0 <= fr) (hb : 0 <= fb) :
    0 <= fr + fb := Int.add_nonneg hr hb

theorem biconnected_traversable_count (k : Nat) (hk : 2 <= k) :
    1 <= k - 1 := Nat.sub_le_sub_right hk 1

end WarehouseBiconnectedLayout
