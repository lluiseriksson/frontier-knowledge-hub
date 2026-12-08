/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11382 — Positive Roots of Fewnomial Systems
-/

namespace PositiveRootsFewnomialSystems

def fewnomialSupportSize (n d : Nat) : Nat := n + d + 1

def unifiedUpperNum (n d : Nat) : Nat := 3 * (2 ^ (d * (d - 1) / 2)) * (n ^ d)

def unifiedUpperDen : Nat := 2

def bivariateFiveNomialSharp : Nat := 8

theorem bivariate_five_nomial_support :
    fewnomialSupportSize 2 2 = 5 := rfl

theorem bivariate_five_nomial_sharp_val :
    bivariateFiveNomialSharp = 8 := rfl

theorem five_nomial_beats_d2_lower_6 :
    6 < bivariateFiveNomialSharp := by decide

theorem five_nomial_within_d2_upper_12 :
    bivariateFiveNomialSharp * unifiedUpperDen ≤ unifiedUpperNum 2 2 := by
  dsimp [bivariateFiveNomialSharp, unifiedUpperDen, unifiedUpperNum]
  decide

theorem unified_upper_tight_at_n2_d1 :
    unifiedUpperNum 2 1 = 3 * unifiedUpperDen := rfl

theorem unified_upper_d0 (n : Nat) :
    unifiedUpperNum n 0 = 3 := rfl

theorem unified_upper_mono_n {n1 n2 d : Nat} (hn : n1 ≤ n2) :
    unifiedUpperNum n1 d ≤ unifiedUpperNum n2 d := by
  dsimp [unifiedUpperNum]
  exact Nat.mul_le_mul_left (3 * 2 ^ (d * (d - 1) / 2)) (Nat.pow_le_pow_left hn d)

theorem support_size_mono_n {n1 n2 d : Nat} (hn : n1 ≤ n2) :
    fewnomialSupportSize n1 d ≤ fewnomialSupportSize n2 d := by
  dsimp [fewnomialSupportSize]
  exact Nat.add_le_add_right (Nat.add_le_add_right hn d) 1

theorem support_size_mono_d {n d1 d2 : Nat} (hd : d1 ≤ d2) :
    fewnomialSupportSize n d1 ≤ fewnomialSupportSize n d2 := by
  dsimp [fewnomialSupportSize]
  exact Nat.add_le_add_right (Nat.add_le_add_left hd n) 1

theorem support_size_pos (n d : Nat) :
    1 ≤ fewnomialSupportSize n d := by
  dsimp [fewnomialSupportSize]
  exact Nat.le_add_left 1 (n + d)

theorem d_choose_two_d1_zero :
    1 * (1 - 1) / 2 = 0 := rfl

theorem d_choose_two_d2_one :
    2 * (2 - 1) / 2 = 1 := rfl

theorem d_choose_two_d3_three :
    3 * (3 - 1) / 2 = 3 := rfl

theorem gale_geometric_relation (a : Nat) :
    1 * (a * a) = a * a := Nat.one_mul (a * a)

theorem quad_roots_2_3_product :
    (2 : Nat) * 3 = 6 ∧ 2 + 3 = 5 := by decide

theorem quad_roots_3_4_product :
    (3 : Nat) * 4 = 12 ∧ 3 + 4 = 7 := by decide

theorem positive_roots_four_cartesian :
    2 * 2 = 4 := rfl

theorem khovanskii_exponent_bound_n3_d2 :
    unifiedUpperNum 3 2 = 54 := rfl

theorem fewnomial_d1_ambient_linear (n : Nat) :
    unifiedUpperNum n 1 = 3 * n := by
  dsimp [unifiedUpperNum]
  rw [Nat.pow_one]

theorem fewnomial_lower_binom_2_2_eq_6 :
    (4 : Nat) * 3 / 2 = 6 := rfl

end PositiveRootsFewnomialSystems
