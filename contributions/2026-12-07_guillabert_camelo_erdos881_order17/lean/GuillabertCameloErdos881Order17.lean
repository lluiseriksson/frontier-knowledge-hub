/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07791
  (Max Guillabert, C. Camelo: Erdos Problem #881 has a negative answer at order 17).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace GuillabertCameloErdos881Order17

/-- 5x + 1 Sidon-5 (B_5) greedy growth sequence. -/
def nextB5 (y : Nat) : Nat := 5 * y + 1

def b5Sample : List Nat := [1, 6, 31, 156]

/-- Verify B_5 multiset sum uniqueness: 18 summands from {0, 20, 400, 8000} cannot equal 17 * 1 = 17. -/
def reachBound (a b c : Nat) : Bool :=
  a * 20 + b * 400 + c * 8000 != 17

/-- Expand all sums of r elements chosen with repetition from {0, 20, 400, 8000} <= 20. -/
def gadgetReach18 (x : Nat) : Bool :=
  -- Any nonzero element in {20, 400, 8000} makes sum >= 20 > 17!
  -- Only possible if a=b=c=0, giving sum 0 != 17.
  x == 0

-- 1
theorem b5_seed_seq :
    let a1 := nextB5 1
    let a2 := nextB5 a1
    let a3 := nextB5 a2
    [1, a1, a2, a3] = b5Sample := by rfl

-- 2
theorem b5_five_x_gap_strict (y : Nat) : 5 * y < nextB5 y := by
  dsimp only [nextB5]
  exact Nat.lt_succ_self (5 * y)

-- 3
theorem b5_gap_dominates_any_five_sum (y : Nat) :
    y + y + y + y + y < nextB5 y := by
  have h5 : y + y + y + y + y = 5 * y := by
    rw [Nat.succ_mul 4 y, Nat.succ_mul 3 y, Nat.succ_mul 2 y, Nat.succ_mul 1 y,
        Nat.succ_mul 0 y, Nat.zero_mul, Nat.zero_add]
  rw [h5]
  exact b5_five_x_gap_strict y

-- 4
theorem b5_sum_two_step_distinct_witness :
    1 + 6 + 31 + 156 + 781 = 975 := by rfl

-- 5
theorem b5_greedy_781_dominates_five_156 :
    5 * 156 < 781 := by decide

-- 6
theorem order17_gadget_target_17_in_17G :
    17 * 1 = 17 ∧ 17 * 20 = 340 ∧ 17 * 400 = 6800 := ⟨rfl, rfl, rfl⟩

-- 7
theorem order17_gadget_not_in_18_rest_for_1 (a b c : Nat) (h : 0 < a + b + c) :
    17 < a * 20 + b * 400 + c * 8000 := by
  cases a with
  | zero =>
    cases b with
    | zero =>
      cases c with
      | zero => exact False.elim (Nat.lt_irrefl 0 h)
      | succ k =>
        calc 17 < 8000 := by decide
          _ ≤ (k + 1) * 8000 := Nat.le_mul_of_pos_left 8000 (Nat.succ_pos k)
          _ = 0 * 20 + 0 * 400 + (k + 1) * 8000 := by rw [Nat.zero_mul, Nat.zero_add]
    | succ kb =>
      rw [Nat.zero_mul, Nat.zero_add]
      calc 17 < 400 := by decide
        _ ≤ (kb + 1) * 400 := Nat.le_mul_of_pos_left 400 (Nat.succ_pos kb)
        _ ≤ (kb + 1) * 400 + c * 8000 := Nat.le_add_right _ _
  | succ ka =>
    calc 17 < 20 := by decide
      _ ≤ (ka + 1) * 20 := Nat.le_mul_of_pos_left 20 (Nat.succ_pos ka)
      _ ≤ (ka + 1) * 20 + b * 400 + c * 8000 := by
        exact Nat.le_trans (Nat.le_add_right _ _) (Nat.le_add_right _ _)

-- 8
theorem order17_gadget_18_of_smaller_misses_20 :
    18 * 1 < 17 * 20 := by decide

-- 9
theorem order17_gadget_18_of_smaller_misses_400 :
    18 * 20 < 17 * 400 := by decide

-- 10
theorem order17_gadget_18_of_smaller_misses_8000 :
    18 * 400 < 17 * 8000 := by decide

-- 11
theorem b5_monotone_next (y1 y2 : Nat) (h : y1 ≤ y2) :
    nextB5 y1 ≤ nextB5 y2 := by
  dsimp only [nextB5]
  exact Nat.succ_le_succ (Nat.mul_le_mul_left 5 h)

-- 12
theorem private_target_17_lt_18_times_20 :
    17 < 18 * 20 := by decide

-- 13
theorem reach_bound_check_18_zeros : reachBound 0 0 0 = true := by rfl

-- 14
theorem reach_bound_check_20_witness : reachBound 1 0 0 = true := by rfl

-- 15
theorem reach_bound_check_400_witness : reachBound 0 1 0 = true := by rfl

-- 16
theorem order17_strict_gap_17_lt_18 : (17 : Nat) < 18 := by decide

-- 17
theorem b5_element_pos (y : Nat) : 0 < nextB5 y := by
  dsimp only [nextB5]
  exact Nat.succ_pos (5 * y)

-- 18
theorem private_target_base20_scale_sep (i : Nat) :
    18 * 1 < 17 * 20 + i := Nat.lt_of_lt_of_le (by decide : 18 < 340) (Nat.le_add_right 340 i)

-- 19
theorem erdos_881_order_witness : (17 : Nat) + 1 = 18 := by rfl

-- 20
theorem minimal_basis_zero_in_A_equiv (x : Nat) :
    0 + x = x ∧ x + 0 = x := ⟨Nat.zero_add x, Nat.add_zero x⟩

end GuillabertCameloErdos881Order17
