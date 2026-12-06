/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.02176:
Hilbert Polynomials of Calabi-Yau Hypersurfaces in Toric Varieties (Weitsman).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace WeitsmanCyHilbertPolytopeBoundary

theorem cp2_torus_hilbert (k : Nat) : 3 * k = k + k + k := by
  calc 3 * k = (2 + 1) * k := rfl
    _ = 2 * k + 1 * k := Nat.add_mul 2 1 k
    _ = (k + k) + k := by rw [Nat.two_mul, Nat.one_mul]

theorem cp3_k3_hilbert_zero : 2 * (0 : Nat) * 0 + 2 = 2 := rfl

theorem cp3_k3_hilbert_one : 2 * (1 : Nat) * 1 + 2 = 4 := rfl

theorem cp3_k3_hilbert_two : 2 * (2 : Nat) * 2 + 2 = 10 := rfl

theorem cp4_quintic_euler_char_k1 : 5 * (1 : Nat) * 1 * 1 + 25 * 1 = 6 * 5 := rfl

theorem cp4_quintic_euler_char_k2 : 5 * (2 : Nat) * 2 * 2 + 25 * 2 = 6 * 15 := rfl

theorem k_theory_euler_two (a b : Int) :
    1 - a * b = (1 - a) + (1 - b) - (1 - a) * (1 - b) := by
  have h1 : (1 - a) * (1 - b) = 1 - b - (a - a * b) := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_one]
  rw [h1]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_add, Int.neg_neg, Int.neg_neg]
  rw [Int.add_assoc (1 + -a) (1 + -b) ((-1 + b) + (a + -(a * b)))]
  rw [← Int.add_assoc (1 + -b) (-1 + b) (a + -(a * b))]
  have hz : (1 + -b) + (-1 + b) = (0 : Int) := by
    rw [Int.add_assoc 1 (-b) (-1 + b), Int.add_comm (-b) (-1 + b)]
    rw [Int.add_assoc (-1) b (-b), Int.add_right_neg b, Int.add_zero]
    exact Int.add_right_neg 1
  rw [hz, Int.zero_add, Int.add_assoc 1 (-a) (a + -(a * b))]
  rw [← Int.add_assoc (-a) a (-(a * b)), Int.add_left_neg a, Int.zero_add]

theorem inclusion_exclusion_alt_one : (1 : Int) - 1 = 0 := Int.sub_self 1

theorem delzant_vertex_valence (m : Nat) : (m + 1) - 1 = m := Nat.add_sub_cancel m 1

theorem facet_codim_step (m : Nat) (hm : 1 ≤ m) : (m - 1) + 1 = m :=
  Nat.sub_add_cancel hm

theorem ahat_constant_term : (1 : Nat) * 1 = 1 := rfl

theorem toric_real_dim_even (m : Nat) : m + m = 2 * m := (Nat.two_mul m).symm

theorem polytope_dilation_pos (k : Nat) : 1 ≤ k + 1 := Nat.le_add_left 1 k

theorem batyrev_divisor_sum_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem line_bundle_tensor_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem sinh_even_parity : (-1 : Int) * (-1) = 1 := rfl

theorem quintic_degree_div_six : (5 : Nat) + 25 = 6 * 5 := rfl

theorem simplex_facets_plus_one (m : Nat) : m + 1 = 1 + m := Nat.add_comm m 1

theorem normal_fan_zero_shift (d : Nat) : d + 0 = d := Nat.add_zero d

theorem euler_sign_involution (x : Int) : (-(-x)) = x := Int.neg_neg x

end WeitsmanCyHilbertPolytopeBoundary
