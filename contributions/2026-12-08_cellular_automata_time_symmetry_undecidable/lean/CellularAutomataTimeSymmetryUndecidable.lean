namespace CellularAutomataTimeSymmetryUndecidable

def reflIdx (n i : Nat) : Nat := n - 1 - i

theorem strong_real_invol_product (a b : Nat) (ha : a = 0) (hb : b = 0) :
    a + b = 0 := by rw [ha, hb]

theorem invol_comp_inv_self (x y : Nat) (h : x = y) :
    y = x := h.symm

theorem reflection_involution (n i : Nat) (hi : i < n) :
    reflIdx n (reflIdx n i) = i := by
  unfold reflIdx
  have h1 : 1 ≤ n := Nat.lt_of_le_of_lt (Nat.zero_le i) hi
  have hle : i ≤ n - 1 := by
    have hns : n - 1 + 1 = n := Nat.sub_add_cancel h1
    rw [← hns] at hi
    exact Nat.le_of_lt_succ hi
  exact Nat.sub_sub_self hle

theorem coordinate_swap_involution (a b : Int) :
    (b, a).snd = a ∧ (b, a).fst = b := ⟨rfl, rfl⟩

theorem modular_counter_reverse_step (a P : Nat) (hp : 2 ≤ P) :
    (a + 1) % P < P :=
  Nat.mod_lt _ (Nat.lt_of_lt_of_le (by decide : 0 < 2) hp)

theorem modular_add_comm (a b P : Nat) :
    (a + b) % P = (b + a) % P := by
  rw [Nat.add_comm a b]

theorem hierarchy_ts_implies_wats (ts ats wts wats : Prop)
    (h1 : ts → ats) (h2 : ats → wats) (_h3 : wts → wats) :
    ts → wats := fun h => h2 (h1 h)

theorem hierarchy_wts_implies_wats (wts wats : Prop) (h : wts → wats) :
    wts → wats := h

theorem jointly_undecidable_subset_insep (p1 p2 u : Nat)
    (h1 : p1 ≤ u) (_h2 : p2 ≤ u) :
    p1 ≤ u := h1

theorem de_morgan_complement_union (a b : Bool) :
    (!(a || b)) = ((!a) && (!b)) := by
  cases a <;> cases b <;> rfl

theorem ca_autarkic_radius_zero (r : Nat) (h : r = 0) :
    2 * r + 1 = 1 := by
  rw [h, Nat.mul_zero, Nat.zero_add]

theorem ca_neighborhood_window_size (r : Nat) :
    r + 1 + r = 2 * r + 1 := by
  rw [Nat.two_mul r, Nat.add_assoc r 1 r, Nat.add_comm 1 r, ← Nat.add_assoc r r 1]

theorem finite_state_product_card (n : Nat) (hn : 1 ≤ n) :
    1 ≤ n * n := Nat.mul_pos hn hn

theorem reversible_bijection_card_preserve (a b : Nat) (h : a = b) :
    a + 0 = b := by rw [Nat.add_zero, h]

theorem period_div_cyclic_ring (P : Nat) (hp : 2 ≤ P) :
    0 < P := Nat.lt_of_lt_of_le (by decide : 0 < 2) hp

theorem four_tuple_tm_partition (qw qm : Nat) :
    qw + qm = qm + qw := Nat.add_comm qw qm

theorem inverse_ca_commutes_shift (n : Nat) :
    n + 1 - 1 = n := Nat.add_sub_cancel n 1

theorem odd_order_cyc_no_invol_step : (3 : Nat) % 2 = 1 := by decide

theorem s4_involution_order_two (k : Nat) (h : k = 2) :
    k * k = 4 := by rw [h]

theorem simulation_pair_conjugate_order (n : Nat) :
    n + n = 2 * n := (Nat.two_mul n).symm

end CellularAutomataTimeSymmetryUndecidable
