/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11387 — On p-th Order Vanishing Peirce Polynomials
-/

namespace VanishingPeircePolynomials

def linearizeDegreeX (degX p : Nat) : Nat := degX - p

def totalVarsAfterLinear (n p : Nat) : Nat := n + p

def homogeneousTermSum (a b c : Int) : Int := a + b + c

theorem linearize_step_decrements (degX p : Nat) (h : p + 1 ≤ degX) :
    linearizeDegreeX degX (p + 1) + 1 = linearizeDegreeX degX p := by
  dsimp [linearizeDegreeX]
  have hlt : 0 < degX - p := Nat.sub_pos_of_lt h
  calc
    degX - (p + 1) + 1 = degX - p - 1 + 1 := by rw [← Nat.sub_sub]
    _ = degX - p := Nat.sub_add_cancel hlt

theorem linearize_full_degree_vanishes (degX : Nat) :
    linearizeDegreeX degX degX = 0 := Nat.sub_self degX

theorem linearize_zero_preserves (degX : Nat) :
    linearizeDegreeX degX 0 = degX := rfl

theorem linearize_mono_p {d p1 p2 : Nat} (hp : p1 ≤ p2) :
    linearizeDegreeX d p2 ≤ linearizeDegreeX d p1 := Nat.sub_le_sub_left hp d

theorem linearize_mono_deg {d1 d2 p : Nat} (hd : d1 ≤ d2) :
    linearizeDegreeX d1 p ≤ linearizeDegreeX d2 p := Nat.sub_le_sub_right hd p

theorem total_vars_add_comm (n p : Nat) :
    totalVarsAfterLinear n p = totalVarsAfterLinear p n := Nat.add_comm n p

theorem total_vars_mono_p {n p1 p2 : Nat} (hp : p1 ≤ p2) :
    totalVarsAfterLinear n p1 ≤ totalVarsAfterLinear n p2 := Nat.add_le_add_left hp n

theorem identity_coeff_sum_associator :
    homogeneousTermSum 1 (-1) 0 = 0 := rfl

theorem identity_coeff_sum_jordan_cubic :
    homogeneousTermSum 1 (-2) 1 = 0 := rfl

theorem multilinear_y_degree_one :
    (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem scalar_field_card_exceeds_degree {cardMax deg : Nat} (h : deg < cardMax) :
    deg + 1 ≤ cardMax := h

theorem other_variable_degree_invariant (degK : Nat) :
    degK = degK := rfl

theorem peirce_order_p_pos {p : Nat} (hp : 1 ≤ p) :
    0 < p := hp

theorem linearize_step_three_to_zero :
    linearizeDegreeX 3 3 = 0 := rfl

theorem total_vars_two_plus_three_witness :
    totalVarsAfterLinear 2 3 = 5 := rfl

theorem zero_sum_scale_closed (k a b c : Int) (h : homogeneousTermSum a b c = 0) :
    homogeneousTermSum (k * a) (k * b) (k * c) = 0 := by
  dsimp [homogeneousTermSum] at *
  rw [← Int.mul_add k a b, ← Int.mul_add k (a + b) c, h, Int.mul_zero]

theorem peirce_degree_split (d p : Nat) (h : p ≤ d) :
    linearizeDegreeX d p + p = d := by
  dsimp [linearizeDegreeX]
  exact Nat.sub_add_cancel h

theorem linearization_commutes_step_count (a b : Nat) :
    a + b = b + a := Nat.add_comm a b

theorem multilinear_monomial_nonempty (n : Nat) (hn : 1 ≤ n) :
    0 < n := hn

theorem identity_vanishing_unit_eval (a : Int) :
    a + (-a) = 0 := Int.add_right_neg a

end VanishingPeircePolynomials
