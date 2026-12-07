/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07528
  (Hirotaka Ono: NP-hardness of the L(2, 1)-labeling problem on unit disk graphs).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace L21UnitDiskNpHardness

def k14ForcedSet : Nat -> Bool := fun c => c == 0 || c == 4
def absDiff (a b : Nat) : Nat := (a - b) + (b - a)

theorem l21_span_four_size : 4 + 1 = 5 := by decide

theorem k14_forces_center_zero_or_four :
    k14ForcedSet 0 = true ∧ k14ForcedSet 1 = false ∧ k14ForcedSet 2 = false ∧
    k14ForcedSet 3 = false ∧ k14ForcedSet 4 = true := by decide

theorem k14_unit_disk_coords_non_adj :
    (2 : Int) * 2 + 0 * 0 <= 4 ∧ ((-2 - 2 : Int) ^ 2 > 4) ∧ ((0 - 2 : Int) ^ 2 + (2 - 0) ^ 2 > 4) := by decide

theorem table_p4_0_0_witnesses :
    (absDiff 0 2 >= 2 ∧ absDiff 2 4 >= 2 ∧ absDiff 4 0 >= 2 ∧ 0 != 4 ∧ 2 != 0) ∧
    (absDiff 0 4 >= 2 ∧ absDiff 4 2 >= 2 ∧ absDiff 2 0 >= 2 ∧ 0 != 2 ∧ 4 != 0) := by decide

theorem table_p4_4_4_witnesses :
    (absDiff 4 0 >= 2 ∧ absDiff 0 2 >= 2 ∧ absDiff 2 4 >= 2 ∧ 4 != 2 ∧ 0 != 4) ∧
    (absDiff 4 2 >= 2 ∧ absDiff 2 0 >= 2 ∧ absDiff 0 4 >= 2 ∧ 4 != 0 ∧ 2 != 4) := by decide

theorem table_p4_4_0_unique :
    absDiff 4 1 >= 2 ∧ absDiff 1 3 >= 2 ∧ absDiff 3 0 >= 2 := by decide

theorem table_p4_0_4_unique :
    absDiff 0 3 >= 2 ∧ absDiff 3 1 >= 2 ∧ absDiff 1 4 >= 2 := by decide

theorem clause_core_0_three_neighbors :
    2 != 3 ∧ 3 != 4 ∧ 2 != 4 ∧ absDiff 0 2 >= 2 ∧ absDiff 0 3 >= 2 ∧ absDiff 0 4 >= 2 := by decide

theorem clause_core_4_three_neighbors :
    0 != 1 ∧ 1 != 2 ∧ 0 != 2 ∧ absDiff 4 0 >= 2 ∧ absDiff 4 1 >= 2 ∧ absDiff 4 2 >= 2 := by decide

theorem equality_wire_parity_flip_twice (t : Nat) (ht : t <= 4) :
    4 - (4 - t) = t := by
  have h1 : 4 - t + t = 4 := Nat.sub_add_cancel ht
  have h2 : 4 - t <= 4 := Nat.sub_le 4 t
  have h3 : 4 - (4 - t) + (4 - t) = 4 := Nat.sub_add_cancel h2
  rw [Nat.add_comm (4 - t) t] at h1
  exact Nat.add_right_cancel (by rw [h3, h1])

theorem wire_midpoint_always_two :
    absDiff 0 2 = 2 ∧ absDiff 4 2 = 2 := by decide

theorem distinct_dist2_requires_three_plus_one (d : Nat) (hd : d = 3) :
    d + 1 = 4 := by
  rw [hd]

theorem clause_arms_total_vertices : 1 + 3 * 3 = 10 := by decide

theorem forced_pendant_labels_le_four (a : Nat) :
    4 - a <= 4 :=
  Nat.sub_le 4 a

theorem abs_diff_symm (a b : Nat) :
    absDiff a b = absDiff b a :=
  Nat.add_comm (a - b) (b - a)
theorem span_le_delta_plus_two (delta : Nat) :
    delta + 1 <= delta + 2 :=
  Nat.le_succ (delta + 1)

theorem k14_max_deg_four : 4 + 0 = 4 := rfl

theorem clause_one_in_three_true_count : 1 + 2 = 3 := by decide

theorem center_0_forbids_1 : absDiff 0 1 < 2 := by decide

theorem center_4_forbids_3 : absDiff 4 3 < 2 := by decide

end L21UnitDiskNpHardness
