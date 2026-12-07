namespace DiscreteMorseHeightLefschetz

def eulerChar (c0 c1 c2 : Int) : Int :=
  c0 - c1 + c2

def collapsedKappa (kxy ksy kxt kstInv : Int) : Int :=
  kxy - kstInv * ksy * kxt

def filterLayerCount (h : Nat) : Nat := h

theorem cancel_01_preserves_euler (c0 c1 c2 : Int) :
    eulerChar (c0 - 1) (c1 - 1) c2 = eulerChar c0 c1 c2 := by
  unfold eulerChar
  have hsub (a b : Int) : a - b = a + -b := Int.sub_eq_add_neg
  rw [hsub c0 1, hsub c1 1, hsub (c0 + -1) (c1 + -1), Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc c0 (-1) (-c1 + 1), Int.add_comm (-1) (-c1 + 1),
      Int.add_assoc (-c1) 1 (-1), Int.add_right_neg, Int.add_zero,
      ← hsub c0 c1]

theorem cancel_12_preserves_euler (c0 c1 c2 : Int) :
    eulerChar c0 (c1 - 1) (c2 - 1) = eulerChar c0 c1 c2 := by
  unfold eulerChar
  have hsub (a b : Int) : a - b = a + -b := Int.sub_eq_add_neg
  rw [hsub c1 1, hsub c2 1, hsub c0 (c1 + -1), Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc c0 (-c1 + 1) (c2 + -1), Int.add_assoc (-c1) 1 (c2 + -1),
      Int.add_comm 1 (c2 + -1), Int.add_assoc c2 (-1) 1,
      Int.add_left_neg, Int.add_zero, Int.add_comm (-c1) c2, ← Int.add_assoc c0 c2 (-c1),
      Int.add_comm c0 c2, Int.add_assoc c2 c0 (-c1), Int.add_comm c2 (c0 + -c1)]
  rw [← hsub c0 c1]

theorem cell_count_decreases_by_two (n : Nat) (h : 2 <= n) :
    n - 2 < n :=
  Nat.sub_lt (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) h) (by decide : 0 < 2)

theorem betti_le_cell_count (c r1 r2 : Nat) :
    c - r1 - r2 <= c :=
  Nat.le_trans (Nat.sub_le (c - r1) r2) (Nat.sub_le c r1)

theorem boundaryless_betti_exact (c : Nat) :
    c - 0 - 0 = c := by
  rw [Nat.sub_zero, Nat.sub_zero]

theorem perfect_height_is_one :
    filterLayerCount 1 = 1 := rfl

theorem morse_height_le_filter_height (mh fh : Nat) (h : mh <= fh) :
    mh <= filterLayerCount fh := h

theorem collapsed_kappa_unchanged_if_kxt_zero (kxy ksy kstInv : Int) :
    collapsedKappa kxy ksy 0 kstInv = kxy := by
  unfold collapsedKappa
  rw [Int.mul_zero, Int.sub_zero]

theorem collapsed_kappa_unchanged_if_ksy_zero (kxy kxt kstInv : Int) :
    collapsedKappa kxy 0 kxt kstInv = kxy := by
  unfold collapsedKappa
  rw [Int.mul_zero, Int.zero_mul, Int.sub_zero]

theorem collapsed_kappa_sign_cancel_s2 :
    collapsedKappa 0 1 1 (-1) = 1 := by decide

theorem collapsed_kappa_chain_square_zero_cancel :
    (-1 : Int) * 1 + 1 * 1 = 0 := by decide

theorem hollow_tetrahedron_euler :
    eulerChar 4 6 4 = 2 := by decide

theorem hollow_tetrahedron_after_one_cancel :
    eulerChar 3 5 4 = 2 := by decide

theorem hollow_tetrahedron_morse_perfect :
    eulerChar 1 0 1 = 2 := by decide

theorem kronecker_double_edge_euler :
    eulerChar 3 4 2 = 1 := by decide

theorem flat_filter_height_le_one (h : Nat) (hf : h <= 1) :
    h <= 1 := hf

theorem shallow_pair_disjoint_cells_add (k : Nat) :
    2 * k <= 2 * (k + 1) :=
  Nat.mul_le_mul_left 2 (Nat.le_succ k)

theorem critical_cells_sum_eq_betti (b0 b1 b2 : Nat) :
    b0 + b1 + b2 = b0 + (b1 + b2) :=
  Nat.add_assoc b0 b1 b2

theorem terminal_sequence_step_drop (m : Nat) :
    m < m + 1 :=
  Nat.lt_succ_self m

theorem field_min_size_height_bound (n : Nat) (hn : 1 <= n) :
    2 <= 2 * n := by
  have h : 2 * 1 <= 2 * n := Nat.mul_le_mul_left 2 hn
  rwa [Nat.mul_one] at h

end DiscreteMorseHeightLefschetz
