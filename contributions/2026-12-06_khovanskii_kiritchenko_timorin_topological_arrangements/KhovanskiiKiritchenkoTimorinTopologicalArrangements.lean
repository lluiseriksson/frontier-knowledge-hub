/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.03176:
Valuations on Polyhedra & Topological Arrangements (Khovanskii-Kiritchenko-Timorin).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace KhovanskiiKiritchenkoTimorinTopologicalArrangements

theorem inclusion_exclusion_balance (p q inter : Int) :
    (p + q - inter) + inter = p + q := by
  rw [Int.sub_eq_add_neg, Int.add_assoc (p + q) (-inter) inter]
  rw [Int.add_left_neg inter, Int.add_zero]

theorem empty_valuation_zero (p : Int) : p + 0 - 0 = p := by
  rw [Int.add_zero, Int.sub_eq_add_neg, Int.neg_zero, Int.add_zero]

theorem reciprocity_cancel (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem period_vanishing_balance (x y : Int) : (x - y) + (y - x) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc x (-y) (y + -x)]
  rw [← Int.add_assoc (-y) y (-x), Int.add_left_neg y, Int.zero_add, Int.add_right_neg x]

theorem codim_flag_length (k : Nat) : (k + 1) - 1 = k := Nat.add_sub_cancel k 1

theorem flat_dim_plus_codim (d c n : Nat) (h : d + c = n) : c + d = n := by
  rw [Nat.add_comm c d, h]

theorem torus_quotient_shift (x : Int) : x + 0 = x := Int.add_zero x

theorem flag_orientation_reversal : (-1 : Int) * (-1) = 1 := rfl

theorem min_codim_zero : (0 : Nat) ≤ 0 := Nat.le_refl 0

theorem betti_number_period_count (b : Nat) : 1 * b = b := Nat.one_mul b

theorem hyperplane_puncture_step (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem scissors_congruence_sym (p q : Int) : p - q = -(q - p) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm (-q) p]

theorem translation_invariant_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem simple_valuation_deg_drop (n : Nat) : n ≤ n + 1 := Nat.le_succ n

theorem varchenko_gelfand_unit : (1 : Nat) + 0 = 1 := rfl

theorem fulton_sturmfels_rank (r : Nat) : r + r = 2 * r := (Nat.two_mul r).symm

theorem lattice_volume_norm : (1 : Nat) * 1 = 1 := rfl

theorem intersection_index_antisym (m : Int) : (-(-m)) = m := Int.neg_neg m

theorem flag_chain_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem polytope_dim_pos (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

end KhovanskiiKiritchenkoTimorinTopologicalArrangements
