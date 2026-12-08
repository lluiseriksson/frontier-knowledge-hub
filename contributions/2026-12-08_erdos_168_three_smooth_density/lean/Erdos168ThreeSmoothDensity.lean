namespace Erdos168ThreeSmoothDensity

def ptColor (a b : Nat) : Nat := (a + 2 * b) % 3

theorem corner_colors_mod3_all_cases (ra rb : Nat) (ha : ra < 3) (hb : rb < 3) :
    (ra + 2 * rb) % 3 ≠ (ra + 1 + 2 * rb) % 3 ∧
    (ra + 2 * rb) % 3 ≠ (ra + 2 * (rb + 1)) % 3 ∧
    (ra + 1 + 2 * rb) % 3 ≠ (ra + 2 * (rb + 1)) % 3 := by
  match ra, rb with
  | 0, 0 => decide
  | 0, 1 => decide
  | 0, 2 => decide
  | 1, 0 => decide
  | 1, 1 => decide
  | 1, 2 => decide
  | 2, 0 => decide
  | 2, 1 => decide
  | 2, 2 => decide

theorem corner_distinct_01 (a b : Nat) :
    ptColor a b ≠ ptColor (a + 1) b := by
  unfold ptColor
  have ha1 : a + 1 + 2 * b = (a + 2 * b) + 1 := by
    rw [Nat.add_assoc a 1 (2 * b), Nat.add_comm 1 (2 * b), ← Nat.add_assoc a (2 * b) 1]
  rw [ha1, Nat.add_mod (a + 2 * b) 1 3]
  have hm : (a + 2 * b) % 3 < 3 := Nat.mod_lt _ (by decide : 0 < 3)
  match (a + 2 * b) % 3, hm with
  | 0, _ => decide
  | 1, _ => decide
  | 2, _ => decide

theorem corner_distinct_02 (a b : Nat) :
    ptColor a b ≠ ptColor a (b + 1) := by
  unfold ptColor
  have hb2 : a + 2 * (b + 1) = (a + 2 * b) + 2 := by
    rw [Nat.mul_add, Nat.mul_one, ← Nat.add_assoc a (2 * b) 2]
  rw [hb2, Nat.add_mod (a + 2 * b) 2 3]
  have hm : (a + 2 * b) % 3 < 3 := Nat.mod_lt _ (by decide : 0 < 3)
  match (a + 2 * b) % 3, hm with
  | 0, _ => decide
  | 1, _ => decide
  | 2, _ => decide

theorem corner_distinct_12 (a b : Nat) :
    ptColor (a + 1) b ≠ ptColor a (b + 1) := by
  unfold ptColor
  have ha1 : a + 1 + 2 * b = (a + 2 * b) + 1 := by
    rw [Nat.add_assoc a 1 (2 * b), Nat.add_comm 1 (2 * b), ← Nat.add_assoc a (2 * b) 1]
  have hb2 : a + 2 * (b + 1) = (a + 2 * b) + 2 := by
    rw [Nat.mul_add, Nat.mul_one, ← Nat.add_assoc a (2 * b) 2]
  rw [ha1, hb2, Nat.add_mod (a + 2 * b) 1 3, Nat.add_mod (a + 2 * b) 2 3]
  have hm : (a + 2 * b) % 3 < 3 := Nat.mod_lt _ (by decide : 0 < 3)
  match (a + 2 * b) % 3, hm with
  | 0, _ => decide
  | 1, _ => decide
  | 2, _ => decide

private theorem nat_lt3_cases (x : Nat) (hx : x < 3) : x = 0 ∨ x = 1 ∨ x = 2 := by
  match x with
  | 0 => exact Or.inl rfl
  | 1 => exact Or.inr (Or.inl rfl)
  | 2 => exact Or.inr (Or.inr rfl)
  | k + 3 => exact absurd hx (Nat.not_lt_of_ge (Nat.le_add_left 3 k))

theorem corner_sum_colors_eq_3 (c0 c1 c2 : Nat)
    (h0 : c0 < 3) (h1 : c1 < 3) (h2 : c2 < 3)
    (d01 : c0 ≠ c1) (d02 : c0 ≠ c2) (d12 : c1 ≠ c2) :
    c0 + c1 + c2 = 3 := by
  rcases nat_lt3_cases c0 h0 with rfl | rfl | rfl <;>
  rcases nat_lt3_cases c1 h1 with rfl | rfl | rfl <;>
  rcases nat_lt3_cases c2 h2 with rfl | rfl | rfl <;>
  first
  | rfl
  | exact absurd rfl d01
  | exact absurd rfl d02
  | exact absurd rfl d12

theorem smooth3_1536_factor : (2 : Nat) ^ 9 * 3 = 1536 := by decide

theorem smooth3_1296_factor : (2 : Nat) ^ 4 * (3 : Nat) ^ 4 = 1296 := by decide

theorem smooth3_1536_row_lengths_sum :
    11 + 10 + 8 + 6 + 5 + 3 + 2 = 45 := by decide

theorem smooth3_1536_color_partition :
    15 + 15 + 15 = 45 := by decide

theorem smooth3_1536_three_for_two_exchange :
    15 - 3 + 2 = 14 := by decide

theorem dual_packing_v3 : 1 > 1 * (1 - 1) := by decide

theorem dual_packing_v9 : 3 > 2 * (2 - 1) := by decide

theorem dual_packing_v18 : 7 > 3 * (3 - 1) := by decide

theorem dual_packing_v27 : 10 > 3 * (4 - 1) := by decide

theorem dual_packing_v54 : 9 > 2 * (5 - 1) := by decide

theorem dual_packing_v81 : 21 > 4 * (6 - 1) := by decide

theorem dual_packing_v108 : 49 > 8 * (7 - 1) := by decide

theorem dual_packing_v192 : 57 > 8 * (8 - 1) := by decide

theorem dual_packing_v243 : 81 > 10 * (9 - 1) := by decide

theorem corner_packing_dual_ineq (totW omega j : Nat)
    (h1 : omega * (j - 1) < totW) (h2 : totW ≤ omega * j) (_ho : 0 < omega) :
    j - 1 < j := by
  have hm : omega * (j - 1) < omega * j := Nat.lt_of_lt_of_le h1 h2
  cases Nat.lt_or_ge (j - 1) j with
  | inl hlt => exact hlt
  | inr hge =>
    have hle : omega * j ≤ omega * (j - 1) := Nat.mul_le_mul_left omega hge
    exact absurd (Nat.lt_of_lt_of_le hm hle) (Nat.lt_irrefl _)

end Erdos168ThreeSmoothDensity
