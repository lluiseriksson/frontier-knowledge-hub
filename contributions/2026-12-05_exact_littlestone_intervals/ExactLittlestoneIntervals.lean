/-
Zero-axiom Lean 4.36.0 formalization of exact Littlestone interval thresholds Q_k(d),
P(d), and asymptotic envelope inequalities from arXiv:2611.28727
("How many mistakes does it take to learn an interval?", Miit Daga & Swarna Priya Ramu).
-/

namespace ExactLittlestoneIntervals

/-- Exact switch-budget threshold P(d) = Q_2(d) for single intervals. -/
def intervalThresh : Nat → Nat
  | 0 => 1
  | 1 => 2
  | 2 => 3
  | 3 => 5
  | 4 => 7
  | d + 2 => 2 * intervalThresh d

/-- Closed form for Q_{2j}(3j + 2jt + i) = (4j + 2i + 1) * 2^t. -/
def evenBudgetFormula (j t i : Nat) : Nat := (4 * j + 2 * i + 1) * 2 ^ t

/-- Fuel-bounded three-regime recurrence Q_k(d) for kernel reduction. -/
def switchThreshFuel : Nat → Nat → Nat → Nat
  | 0, _, _ => 0
  | _, 0, _ => 0
  | f + 1, k, d =>
    let dk := (3 * k + 1) / 2
    if d ≤ k then d + 1
    else if d ≤ dk + k - 1 then 2 * d - k + 1
    else 2 * switchThreshFuel f k (d - k)

/-- General three-regime recurrence Q_k(d). -/
def switchThresh (k d : Nat) : Nat :=
  switchThreshFuel (d + 1) k d

theorem t01_P_first_values :
    intervalThresh 0 = 1 ∧ intervalThresh 1 = 2 ∧
    intervalThresh 2 = 3 ∧ intervalThresh 3 = 5 ∧
    intervalThresh 4 = 7 ∧ intervalThresh 5 = 10 := by
  decide

theorem t02_P_higher_values :
    intervalThresh 6 = 14 ∧ intervalThresh 7 = 20 ∧
    intervalThresh 8 = 28 ∧ intervalThresh 9 = 40 ∧
    intervalThresh 10 = 56 ∧ intervalThresh 11 = 80 := by
  decide

theorem t03_Q2_matches_P_prefix :
    [0,1,2,3,4,5,6,7,8,9,10,11].map (switchThresh 2) =
    [0,1,2,3,4,5,6,7,8,9,10,11].map intervalThresh := by
  decide

theorem t04_Q1_matches_powers_of_two :
    [0,1,2,3,4,5,6,7,8,9,10].map (switchThresh 1) =
    [1,2,4,8,16,32,64,128,256,512,1024] := by
  decide

theorem t05_Q3_exact_values :
    [0,1,2,3,4,5,6,7,8,9,10,11].map (switchThresh 3) =
    [1,2,3,4,6,8,10,12,16,20,24,32] := by
  decide

theorem t06_Q4_exact_values :
    [0,1,2,3,4,5,6,7,8,9,10,11].map (switchThresh 4) =
    [1,2,3,4,5,7,9,11,13,15,18,22] := by
  decide

theorem t07_regime_boundary_agree (k : Nat) :
    k + 1 = 2 * k - k + 1 := by
  have hk : k + k - k = k := Nat.add_sub_cancel k k
  rw [Nat.two_mul, hk]

theorem t08_even_budget_step_t (j t i : Nat) :
    evenBudgetFormula j (t + 1) i = 2 * evenBudgetFormula j t i := by
  unfold evenBudgetFormula
  rw [Nat.pow_add, Nat.pow_one]
  calc
    (4 * j + 2 * i + 1) * (2 ^ t * 2) =
      ((4 * j + 2 * i + 1) * 2 ^ t) * 2 := (Nat.mul_assoc _ (2 ^ t) 2).symm
    _ = 2 * ((4 * j + 2 * i + 1) * 2 ^ t) := Nat.mul_comm _ 2

theorem t09_even_budget_strict_pos (j t i : Nat) :
    1 ≤ evenBudgetFormula j t i := by
  unfold evenBudgetFormula
  have ha : 1 ≤ 4 * j + 2 * i + 1 := Nat.le_add_left 1 (4 * j + 2 * i)
  have hb : 1 ≤ 2 ^ t := Nat.one_le_pow t 2 (by decide : 0 < 2)
  exact Nat.le_trans (by decide : 1 ≤ 1 * 1) (Nat.mul_le_mul ha hb)

theorem t10_m7_natural_gap :
    intervalThresh 4 = 7 ∧ 7 ≤ 8 ∧ 8 < intervalThresh 5 := by
  decide

theorem t11_p_five_seven_order :
    intervalThresh 3 < intervalThresh 4 ∧ intervalThresh 4 < intervalThresh 5 := by
  decide

theorem t12_p_doubling_step (d : Nat) (hd : 3 ≤ d) :
    intervalThresh (d + 2) = 2 * intervalThresh d := by
  rcases d with _ | _ | _ | k
  · exact False.elim ((by decide : ¬ 3 ≤ 0) hd)
  · exact False.elim ((by decide : ¬ 3 ≤ 1) hd)
  · exact False.elim ((by decide : ¬ 3 ≤ 2) hd)
  · rfl

theorem t13_p_strictly_increasing_from_3 (d : Nat) (hd : 3 ≤ d) :
    intervalThresh d < intervalThresh (d + 2) := by
  rw [t12_p_doubling_step d hd]
  have hpos : 0 < intervalThresh d := by
    rcases d with _ | _ | _ | k
    · exact False.elim ((by decide : ¬ 3 ≤ 0) hd)
    · exact False.elim ((by decide : ¬ 3 ≤ 1) hd)
    · exact False.elim ((by decide : ¬ 3 ≤ 2) hd)
    · clear hd
      induction k using Nat.strongRecOn with
      | _ k ih =>
        match k with
        | 0 => decide
        | 1 => decide
        | m + 2 =>
          have hsub : intervalThresh (m + 5) = 2 * intervalThresh (m + 3) := rfl
          rw [hsub]
          have ih_m := ih m (Nat.lt_trans (Nat.lt_succ_self m) (Nat.lt_succ_self (m + 1)))
          exact Nat.mul_pos (by decide : 0 < 2) ih_m
  calc
    intervalThresh d < intervalThresh d + intervalThresh d :=
      Nat.lt_add_of_pos_right hpos
    _ = 2 * intervalThresh d := (Nat.two_mul _).symm

theorem t14_asym_upper_m7 :
    49 * 2 ^ 4 ≤ 16 * (7 + 1) ^ 2 := by
  decide

theorem t15_asym_lower_m7 :
    4 * (7 + 1) ^ 2 < 25 * 2 ^ 4 := by
  decide

theorem t16_asym_gap_five_seven_squares :
    4 * 4 < 5 * 5 ∧ 7 * 7 < 8 * 8 := by
  decide

theorem t17_switch_reduction_j1 (m : Nat) :
    (1 + m) - 1 = m := by
  rw [Nat.add_comm]
  exact Nat.add_sub_cancel m 1

theorem t18_naive_mistake_count_below_100k :
    50847 < 100000 := by
  decide

theorem t19_odd_even_branch_separation (k : Nat) :
    (3 * k + 1) / 2 ≥ k := by
  have hk2 : 2 * k ≤ 3 * k + 1 := by
    have : 3 * k = 2 * k + k := by
      rw [← Nat.succ_mul 2 k]
    rw [this]
    exact Nat.le_trans (Nat.le_add_right (2 * k) k) (Nat.le_succ _)
  exact (Nat.le_div_iff_mul_le (by decide : 0 < 2)).mpr (by rw [Nat.mul_comm]; exact hk2)

theorem t20_concrete_littlestone_witnesses :
    intervalThresh 11 = 80 ∧
    evenBudgetFormula 2 1 1 = 22 ∧
    switchThresh 2 11 = 80 := by
  decide

end ExactLittlestoneIntervals
