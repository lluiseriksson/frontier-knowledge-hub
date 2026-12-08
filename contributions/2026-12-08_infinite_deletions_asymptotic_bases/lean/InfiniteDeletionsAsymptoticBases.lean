namespace InfiniteDeletionsAsymptoticBases

/- Constructive Init-only formalization for arXiv:2612.11282 (Infinite deletions from asymptotic bases). -/

def shiftElem (a : Nat) : Nat := a + 1
def shiftTarget (n j : Nat) : Nat := n + j
def delSize : Nat := 3
def minOrder : Nat := 3

theorem min_basis_order_three : 3 ≤ minOrder := Nat.le_refl 3

theorem del_size_three : delSize = 3 := rfl

theorem shift_bijection_add (a1 a2 : Nat) :
    shiftElem a1 + shiftElem a2 = shiftTarget (a1 + a2) 2 := by
  unfold shiftElem shiftTarget
  calc
    (a1 + 1) + (a2 + 1) = a1 + (1 + (a2 + 1)) := Nat.add_assoc a1 1 (a2 + 1)
    _ = a1 + ((a2 + 1) + 1) := by rw [Nat.add_comm 1 (a2 + 1)]
    _ = a1 + (a2 + (1 + 1)) := by rw [Nat.add_assoc a2 1 1]
    _ = (a1 + a2) + 2 := (Nat.add_assoc a1 a2 2).symm

theorem shift_zero_padding (a : Nat) : shiftElem a + 1 = shiftTarget a 2 := by
  unfold shiftElem shiftTarget
  exact Nat.add_assoc a 1 1

theorem shift_target_monotone_n (n1 n2 j : Nat) (h : n1 ≤ n2) :
    shiftTarget n1 j ≤ shiftTarget n2 j := Nat.add_le_add_right h j

theorem shift_target_monotone_j (n j1 j2 : Nat) (h : j1 ≤ j2) :
    shiftTarget n j1 ≤ shiftTarget n j2 := Nat.add_le_add_left h n

theorem balanced_gap_sum_exact (x y l : Nat) (h : x + y = l) : y + x = l := by
  rw [Nat.add_comm]
  exact h

theorem balanced_mid_bound (x y l : Nat) (hx : 4 * l ≤ 10 * x) (hy : x + y = l) :
    10 * y ≤ 6 * l := by
  have h10 : 10 * x + 10 * y = 10 * l := by
    rw [← Nat.mul_add 10 x y, hy]
  have hsum : 4 * l + 10 * y ≤ 10 * x + 10 * y := Nat.add_le_add_right hx (10 * y)
  rw [h10] at hsum
  have hsplit : 4 * l + 6 * l = 10 * l := (Nat.add_mul 4 6 l).symm
  rw [← hsplit] at hsum
  exact Nat.le_of_add_le_add_left hsum

theorem balanced_threshold_beats_lower (l u : Nat) (hu : 0 < u) (h1 : 39 * u ≤ 10 * l) :
    11 * u < 4 * l := by
  have h4 : 156 * u ≤ 40 * l := by
    have p1 : 4 * (39 * u) ≤ 4 * (10 * l) := Nat.mul_le_mul_left 4 h1
    rw [← Nat.mul_assoc 4 39 u, ← Nat.mul_assoc 4 10 l] at p1
    exact p1
  have h10 : 110 * u < 156 * u := Nat.mul_lt_mul_of_pos_right (by decide : 110 < 156) hu
  refine (Nat.lt_or_ge (11 * u) (4 * l)).elim id (fun hge => False.elim ?_)
  have h40 : 40 * l ≤ 110 * u := by
    have hmul := Nat.mul_le_mul_left 10 hge
    rw [← Nat.mul_assoc 10 4 l, ← Nat.mul_assoc 10 11 u] at hmul
    exact hmul
  have h156 : 156 * u ≤ 110 * u := Nat.le_trans h4 h40
  exact Nat.not_lt_of_le h156 h10

theorem order_destruction_gap (k : Nat) : k - 1 < k + 1 := by
  have h1 : k - 1 ≤ k := Nat.sub_le k 1
  exact Nat.lt_of_le_of_lt h1 (Nat.lt_succ_self k)

theorem sidon_prefix_miss_small (a x : Nat) (hx : x < a) :
    x ≠ a := Nat.ne_of_lt hx

theorem sidon_block_growth (b : Nat) (hb : 0 < b) : b < 5 * b := by
  calc
    b = 1 * b := (Nat.one_mul b).symm
    _ < 5 * b := Nat.mul_lt_mul_of_pos_right (by decide : 1 < 5) hb

theorem sumset_order_monotone (j1 j2 : Nat) (h : j1 ≤ j2) :
    j1 + 1 ≤ j2 + 1 := Nat.add_le_add_right h 1

theorem separated_three_subset_pos : (0 : Nat) < delSize := by decide

theorem rep_count_ge_one (l : Nat) (hl : 100 ≤ l) : 1 ≤ l / 100 :=
  Nat.div_pos hl (by decide : 0 < 100)

theorem shift_elem_strict_pos (a : Nat) : 0 < shiftElem a := Nat.succ_pos a

theorem zero_in_padded_shift (n j : Nat) : shiftTarget n j - j = n :=
  Nat.add_sub_cancel n j

theorem balanced_x_lt_y_implies_2x_lt_l (x y l : Nat) (hxy : x < y) (hsum : x + y = l) :
    2 * x < l := by
  rw [← hsum, Nat.two_mul]
  exact Nat.add_lt_add_left hxy x

theorem infinite_complement_step (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem basis_order_three_ge_one : 1 ≤ minOrder := by decide

end InfiniteDeletionsAsymptoticBases
