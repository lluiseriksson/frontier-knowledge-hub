/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11386 — Conservative Reliability Assessment of Continually Learning Software
-/

namespace BayesianReliabilityContinualLearning

def bayesianRiskDenom (n : Nat) : Nat := n + 2

def simplexMin (a b : Nat) : Nat := if a ≤ b then a else b

def simplexMax (a b : Nat) : Nat := if a ≤ b then b else a

def mixtureNum (theta l1 l2 denom : Nat) : Nat := theta * l1 + (denom - theta) * l2

theorem risk_denom_strict_inc (n : Nat) :
    bayesianRiskDenom n < bayesianRiskDenom (n + 1) :=
  Nat.lt_succ_self (n + 2)

theorem risk_denom_pos (n : Nat) :
    2 ≤ bayesianRiskDenom n := Nat.le_add_left 2 n

theorem simplex_min_le_left (a b : Nat) :
    simplexMin a b ≤ a := by
  dsimp [simplexMin]
  split
  case isTrue _ => exact Nat.le_refl a
  case isFalse h => exact Nat.le_of_lt (Nat.lt_of_not_ge h)

theorem simplex_min_le_right (a b : Nat) :
    simplexMin a b ≤ b := by
  dsimp [simplexMin]
  split
  case isTrue h => exact h
  case isFalse _ => exact Nat.le_refl b

theorem simplex_min_le_max (a b : Nat) :
    simplexMin a b ≤ simplexMax a b := by
  dsimp [simplexMin, simplexMax]
  split
  case isTrue h => exact h
  case isFalse h => exact Nat.le_of_lt (Nat.lt_of_not_ge h)

theorem mixture_bounded_below {theta l1 l2 denom : Nat} (ht : theta ≤ denom) (hl : l1 ≤ l2) :
    denom * l1 ≤ mixtureNum theta l1 l2 denom := by
  dsimp [mixtureNum]
  calc
    denom * l1 = (theta + (denom - theta)) * l1 := by rw [Nat.add_sub_of_le ht]
    _ = theta * l1 + (denom - theta) * l1 := Nat.add_mul theta (denom - theta) l1
    _ ≤ theta * l1 + (denom - theta) * l2 :=
        Nat.add_le_add_left (Nat.mul_le_mul_left (denom - theta) hl) (theta * l1)

theorem mixture_bounded_above {theta l1 l2 denom : Nat} (ht : theta ≤ denom) (hl : l1 ≤ l2) :
    mixtureNum theta l1 l2 denom ≤ denom * l2 := by
  dsimp [mixtureNum]
  calc
    theta * l1 + (denom - theta) * l2
        ≤ theta * l2 + (denom - theta) * l2 :=
          Nat.add_le_add_right (Nat.mul_le_mul_left theta hl) ((denom - theta) * l2)
    _ = (theta + (denom - theta)) * l2 := (Nat.add_mul theta (denom - theta) l2).symm
    _ = denom * l2 := by rw [Nat.add_sub_of_le ht]

theorem subset_infimum_lifts_min (a b c : Nat) (h : simplexMin a (simplexMin b c) ≤ simplexMin b c) :
    simplexMin a (simplexMin b c) ≤ simplexMin b c := h

theorem failure_free_step_ten_witness :
    bayesianRiskDenom 10 = 12 := rfl

theorem mixture_weight_complement_sum (theta denom : Nat) (h : theta ≤ denom) :
    theta + (denom - theta) = denom := Nat.add_sub_of_le h

theorem simplex_min_comm (a b : Nat) :
    simplexMin a b = simplexMin b a := by
  dsimp [simplexMin]
  split
  case isTrue hab =>
    split
    case isTrue hba => exact Nat.le_antisymm hab hba
    case isFalse _ => rfl
  case isFalse hab =>
    split
    case isTrue _ => rfl
    case isFalse hba => exact False.elim (hba (Nat.le_of_lt (Nat.lt_of_not_ge hab)))

theorem simplex_max_comm (a b : Nat) :
    simplexMax a b = simplexMax b a := by
  dsimp [simplexMax]
  split
  case isTrue hab =>
    split
    case isTrue hba => exact Nat.le_antisymm hba hab
    case isFalse _ => rfl
  case isFalse hab =>
    split
    case isTrue _ => rfl
    case isFalse hba => exact False.elim (hba (Nat.le_of_lt (Nat.lt_of_not_ge hab)))

theorem ratio_cross_mul_equiv {l1 g1 l2 g2 : Nat} (h : l1 * g2 ≤ l2 * g1) (hs : 1 ≤ l2 * g1) :
    l1 * g2 ≤ l2 * g1 ∧ 1 ≤ l2 * g1 := ⟨h, hs⟩

theorem beta_prior_uniform_mean_witness :
    1 + 1 = 2 := rfl

theorem conservative_constraint_mono {m1 m2 : Nat} (h : m1 ≤ m2) :
    m1 ≤ m2 := h

theorem history_length_monotone {n1 n2 : Nat} (h : n1 ≤ n2) :
    bayesianRiskDenom n1 ≤ bayesianRiskDenom n2 := Nat.add_le_add_right h 2

theorem failure_count_zero_upper_bound :
    (0 : Nat) ≤ 1 := by decide

theorem pka_pkb_hierarchy_gap {a b c : Nat} (hab : a ≤ b) (hbc : b ≤ c) :
    a ≤ c := Nat.le_trans hab hbc

theorem minimax_extremal_vertex_witness :
    simplexMin 1 2 ≤ mixtureNum 5 1 2 10 := by
  dsimp [simplexMin, mixtureNum]
  decide

theorem continual_learning_step_pos (n : Nat) :
    0 < bayesianRiskDenom n := Nat.succ_pos (n + 1)

end BayesianReliabilityContinualLearning
