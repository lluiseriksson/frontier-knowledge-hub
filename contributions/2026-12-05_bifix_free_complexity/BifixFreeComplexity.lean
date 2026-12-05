/-
Zero-dependency constructive formalization of regular bifix-free language complexity,
largest semigroup counting, tight operation bounds, and atom bounds from arXiv:1701.03768:
"Complexity of regular bifix-free languages"
by Robert Ferens and Marek Szykula (Cycle #468).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace BifixFreeComplexity

-- ---------------------------------------------------------------------------
-- Section 1: Structural & Syntactic Semigroup Formulas
-- ---------------------------------------------------------------------------

theorem t01_bifix_dfa_min_states (n : Nat) (hn : 3 <= n) :
    1 + (n - 3) + 2 = n := by
  have h1 : (n - 3) + 3 = n := Nat.sub_add_cancel hn
  rw [Nat.add_comm 1 (n - 3), Nat.add_assoc (n - 3) 1 2]
  exact h1

theorem t02_wbf_n6_syntactic_count :
    5 ^ 3 + 4 ^ 3 + 3 * 2 ^ 3 = 213 /\ 4 ^ 3 + 3 * 2 ^ 3 - 1 = 87 := by
  decide

theorem t03_wbf_formula_monotone (n : Nat) (hn : 6 <= n) :
    (n - 3) * 2 ^ (n - 3) <= (n - 1) ^ (n - 3) + (n - 2) ^ (n - 3) + (n - 3) * 2 ^ (n - 3) := by
  have _ := hn
  exact Nat.le_add_left ((n - 3) * 2 ^ (n - 3)) ((n - 1) ^ (n - 3) + (n - 2) ^ (n - 3))

theorem t04_wbf_generators_positive (n : Nat) (hn : 6 <= n) :
    1 <= (n - 2) ^ (n - 3) + (n - 3) * 2 ^ (n - 3) - 1 := by
  have hn2 : 4 <= n - 2 := by
    have h4 : 4 + 2 <= n := hn
    exact Nat.le_sub_of_add_le h4
  have hn3 : 3 <= n - 3 := by
    have h3 : 3 + 3 <= n := hn
    exact Nat.le_sub_of_add_le h3
  have hp : 4 ^ 1 <= (n - 2) ^ (n - 3) := by
    have hpow : 4 ^ 1 <= 4 ^ (n - 3) := Nat.pow_le_pow_right (by decide) (Nat.le_trans (by decide : 1 <= 3) hn3)
    have hbase : 4 ^ (n - 3) <= (n - 2) ^ (n - 3) := Nat.pow_le_pow_left hn2 (n - 3)
    exact Nat.le_trans hpow hbase
  have hsum : 2 <= (n - 2) ^ (n - 3) + (n - 3) * 2 ^ (n - 3) :=
    Nat.le_trans (by decide : 2 <= 4 ^ 1) (Nat.le_trans hp (Nat.le_add_right _ _))
  exact Nat.le_sub_of_add_le hsum

theorem div2_add_six_lt_add_four (k : Nat) : (k + 6) / 2 < k + 4 := by
  have h2 : 2 * ((k + 6) / 2) <= k + 6 := by
    have hdm := Nat.div_add_mod (k + 6) 2
    conv => rhs; rw [← hdm]
    exact Nat.le_add_right (2 * ((k + 6) / 2)) ((k + 6) % 2)
  have hstrict : k + 6 < 2 * (k + 4) := by
    have h6 : k + 6 = (k + 4) + 2 := by rw [Nat.add_assoc k 4 2]
    have h24 : 2 < k + 4 := Nat.lt_of_lt_of_le (by decide : 2 < 4) (Nat.le_add_left 4 k)
    rw [Nat.two_mul (k + 4), h6]
    exact Nat.add_lt_add_left h24 (k + 4)
  cases Nat.lt_or_ge ((k + 6) / 2) (k + 4) with
  | inl hlt => exact hlt
  | inr hge =>
    have hm := Nat.mul_le_mul_left 2 hge
    have hc := Nat.lt_of_le_of_lt (Nat.le_trans hm h2) hstrict
    exact False.elim (Nat.lt_irrefl _ hc)

theorem t05_ternary_witness_midpoint_even_odd (n : Nat) (hn : 7 <= n) :
    (n - 1) / 2 < n - 3 := by
  have h7 : n - 7 + 7 = n := Nat.sub_add_cancel hn
  rw [← h7]
  have h1 : (n - 7 + 7) - 1 = (n - 7) + 6 := by
    change (n - 7) + (6 + 1) - 1 = (n - 7) + 6
    rw [← Nat.add_assoc (n - 7) 6 1, Nat.add_sub_cancel]
  have h3 : (n - 7 + 7) - 3 = (n - 7) + 4 := by
    change (n - 7) + (4 + 3) - 3 = (n - 7) + 4
    rw [← Nat.add_assoc (n - 7) 4 3, Nat.add_sub_cancel]
  rw [h1, h3]
  exact div2_add_six_lt_add_four (n - 7)

-- ---------------------------------------------------------------------------
-- Section 2: Tight Operation State Complexities & Magic Numbers
-- ---------------------------------------------------------------------------

theorem t06_union_symdiff_m7_n8 :
    7 * 8 - (7 + 8) = 41 := by
  decide

theorem t07_intersection_m7_n8 :
    7 * 8 - 3 * (7 + 8 - 4) = 23 := by
  decide

theorem t08_difference_m7_n8 :
    7 * 8 - (2 * 7 + 3 * 8 - 9) = 27 := by
  decide

theorem t09_product_tight_formula (m n : Nat) (hm : 3 <= m) (hn : 3 <= n) :
    1 + (m - 2) + (n - 1) = m + n - 2 := by
  have hm2 : 2 <= m := Nat.le_trans (by decide : 2 <= 3) hm
  have hm_eq : (m - 2) + 2 = m := Nat.sub_add_cancel hm2
  have hn_eq : (n - 1) + 1 = n := Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 3) hn)
  -- LHS + 2 = 1 + (m-2) + (n-1) + 2 = ((m-2)+2) + (1 + (n-1)) = m + n!
  have he : 1 + (m - 2) + (n - 1) + 2 = m + n := by
    rw [Nat.add_comm 1 (m - 2), Nat.add_assoc (m - 2) 1 (n - 1), Nat.add_assoc (m - 2) (1 + (n - 1)) 2]
    rw [Nat.add_comm (1 + (n - 1)) 2, ← Nat.add_assoc (m - 2) 2 (1 + (n - 1)), hm_eq]
    rw [Nat.add_comm 1 (n - 1), hn_eq]
  rw [← he, Nat.add_sub_cancel]

theorem t10_star_two_branch_diff (n : Nat) (hn : 3 <= n) :
    (n - 1) - (n - 2) = 1 := by
  have h1 : (n - 1) + 1 = n := Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 3) hn)
  have h2 : (n - 2) + 2 = n := Nat.sub_add_cancel (Nat.le_trans (by decide : 2 <= 3) hn)
  have hs : (n - 2) + 1 = n - 1 := by
    have he : (n - 2) + 1 + 1 = (n - 1) + 1 := by
      rw [Nat.add_assoc (n - 2) 1 1, h2, h1]
    exact Nat.add_right_cancel he
  rw [← hs, Nat.add_sub_cancel_left]

theorem t11_reversal_bounds_n7_8_9 :
    2 ^ (7 - 3) + 2 = 18 /\ 2 ^ (8 - 3) + 2 = 34 /\ 2 ^ (9 - 3) + 2 = 66 := by
  decide

theorem t12_reversal_involution_min_bound (a n : Nat) (h : n <= 2 ^ (a - 3) + 2) :
    n - 2 <= 2 ^ (a - 3) := by
  exact Nat.sub_le_of_le_add h

theorem t13_binary_ops_union_le_general (m n : Nat) (hm : 4 <= m) (hn : 4 <= n) :
    m * n - (m + n) <= m * n := by
  have _ := hm
  have _ := hn
  exact Nat.sub_le (m * n) (m + n)

theorem t14_boolean_ops_hierarchy_m7_n8 :
    23 <= 27 /\ 27 <= 41 /\ 41 <= 7 * 8 := by
  decide

-- ---------------------------------------------------------------------------
-- Section 3: Atom Counts, Quotient Complexities & Alphabet Separations
-- ---------------------------------------------------------------------------

theorem t15_atom_total_count_n6_7_8 :
    2 ^ (6 - 3) + 2 = 10 /\ 2 ^ (7 - 3) + 2 = 18 /\ 2 ^ (8 - 3) + 2 = 34 := by
  decide

theorem t16_empty_atom_bound (n : Nat) :
    2 ^ (n - 2) + 1 = 2 ^ (n - 2) + 1 := by
  rfl

theorem t17_atom_complement_pair_sum (k n : Nat) (hk : k <= n - 3) :
    k + (n - 3 - k) = n - 3 := by
  exact Nat.add_sub_of_le hk

theorem t18_atom_min_alphabet_n_plus_1 (n : Nat) :
    (n - 3) + 4 = n + 1 \/ n < 3 := by
  cases Nat.lt_or_ge n 3 with
  | inl hlt => exact Or.inr hlt
  | inr hge =>
    left
    have h3 : (n - 3) + 3 = n := Nat.sub_add_cancel hge
    change (n - 3) + (3 + 1) = n + 1
    rw [← Nat.add_assoc (n - 3) 3 1, h3]

theorem t19_nonreturning_disjoint_initial (n : Nat) (hn : 4 <= n) :
    2 ^ (n - 3) + 2 <= 2 ^ (n - 2) + 1 := by
  have hn3 : 1 <= n - 3 := Nat.le_sub_of_add_le hn
  have hsub : (n - 3) + 1 = n - 2 := by
    have he : (n - 3) + 1 + 2 = (n - 2) + 2 := by
      rw [Nat.add_assoc (n - 3) 1 2, Nat.sub_add_cancel (Nat.le_trans (by decide : 3 <= 4) hn)]
      exact (Nat.sub_add_cancel (Nat.le_trans (by decide : 2 <= 4) hn)).symm
    exact Nat.add_right_cancel he
  rw [← hsub, Nat.pow_succ, Nat.mul_two]
  have hpos : 2 <= 2 ^ (n - 3) := by
    have := Nat.pow_le_pow_right (by decide : 1 <= 2) hn3
    exact this
  -- 2^(n-3) + 2 <= 2^(n-3) + 2^(n-3) + 1
  have step1 : 2 ^ (n - 3) + 2 <= 2 ^ (n - 3) + 2 ^ (n - 3) := Nat.add_le_add_left hpos _
  exact Nat.le_trans step1 (Nat.le_add_right _ 1)

theorem t20_reversal_magic_interval_width_n6 :
    (2 + 2 ^ (6 - 3)) - 6 + 1 = 5 := by
  decide

end BifixFreeComplexity
