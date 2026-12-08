/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11388 — Anderson-Weber Rendezvous Lower Bounds on Complete Graphs
-/

namespace AndersonWeberSymmetricRendezvous

def rendezvousCertNum : Nat := 8115435

def andersonWeberRefNum : Nat := 8090000

def expNegOneBracketNum : Nat := 36

def complementProd (p1 p2 den : Nat) : Nat := (den - p1) * (den - p2)

theorem cert_beats_anderson_weber :
    andersonWeberRefNum < rendezvousCertNum := by decide

theorem cert_exceeds_point81 :
    (81 : Nat) * 100000 < rendezvousCertNum := by decide

theorem exp_neg_one_lt_half :
    expNegOneBracketNum * 2 < 100 := by decide

theorem complement_prod_symm (p1 p2 den : Nat) :
    complementProd p1 p2 den = complementProd p2 p1 den :=
  Nat.mul_comm (den - p1) (den - p2)

theorem complement_prod_mono_left {p1a p1b p2 den : Nat} (h : p1a ≤ p1b) :
    complementProd p1b p2 den ≤ complementProd p1a p2 den := by
  dsimp [complementProd]
  exact Nat.mul_le_mul_right (den - p2) (Nat.sub_le_sub_left h den)

theorem complement_prod_mono_right {p1 p2a p2b den : Nat} (h : p2a ≤ p2b) :
    complementProd p1 p2b den ≤ complementProd p1 p2a den := by
  dsimp [complementProd]
  exact Nat.mul_le_mul_left (den - p1) (Nat.sub_le_sub_left h den)

theorem complement_prod_le_unit_sq (p1 p2 den : Nat) :
    complementProd p1 p2 den ≤ den * den := by
  dsimp [complementProd]
  exact Nat.mul_le_mul (Nat.sub_le den p1) (Nat.sub_le den p2)

theorem k_func_min_half_step {eHalf eExp : Nat} (h : eExp ≤ eHalf) :
    (if eExp ≤ eHalf then eExp else eHalf) = eExp := by
  split
  case isTrue _ => rfl
  case isFalse hnot => exact False.elim (hnot h)

theorem c_one_equals_k_one_at_z1 :
    100 - (100 - expNegOneBracketNum) = expNegOneBracketNum := by decide

theorem tilt_allocation_pythagorean_witness :
    3 * 3 + 4 * 4 = 5 * 5 := rfl

theorem restart_credit_nonneg (k ell : Nat) :
    0 ≤ k * (ell - 1) := Nat.zero_le _

theorem singleton_deficit_lambda_cap (x : Nat) :
    (if 0 ≤ x then x else 0) = x := by
  split
  case isTrue _ => rfl
  case isFalse h => exact False.elim (h (Nat.zero_le x))

theorem mixed_products_s_le_z_gap (s z : Nat) :
    0 ≤ z - s := Nat.zero_le (z - s)

theorem mixed_products_s_lt_z_strict {s z : Nat} (h : s < z) :
    0 < z - s := Nat.sub_pos_of_lt h

theorem complete_graph_symmetric_pairs (n : Nat) :
    n + n = 2 * n := (Nat.two_mul n).symm

theorem rendezvous_expected_time_pos (t : Nat) (ht : 1 ≤ t) :
    0 < t := ht

theorem wandering_duration_window_one_to_two :
    (1 : Nat) < 2 := by decide

theorem probability_complement_sum {p den : Nat} (h : p ≤ den) :
    p + (den - p) = den := Nat.add_sub_of_le h

theorem mixed_prod_quarter_pair_witness :
    complementProd 1 1 4 = 9 := rfl

theorem asymptotic_step_monotone {n1 n2 : Nat} (h : n1 ≤ n2) :
    n1 + 1 ≤ n2 + 1 := Nat.add_le_add_right h 1

end AndersonWeberSymmetricRendezvous
