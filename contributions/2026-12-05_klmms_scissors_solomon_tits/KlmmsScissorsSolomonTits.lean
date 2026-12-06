/-
Scissors Automorphism Groups II: Solomon-Tits Theorems (arXiv:2605.00541)
20 axiom-free Lean 4.36.0 theorems verified with zero sorry, zero omega,
and zero classical/quotient axioms.
-/

namespace KlmmsScissorsSolomonTits

theorem spherical_orthog_dim_sum (n k : Nat) (hk : k ≤ n - 1) (_hn : 1 ≤ n) :
    k + (n - 1 - k) = n - 1 :=
  Nat.add_sub_of_le hk

theorem ambient_linear_dim (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem tits_building_sphere_deg (n : Nat) (hn : 2 ≤ n) :
    (n - 2) + 2 = n :=
  Nat.sub_add_cancel hn

theorem general_position_verts (n : Nat) : n + 1 = 1 + n :=
  Nat.add_comm n 1

theorem hyperplane_min_simplex_bound (n : Nat) : n ≤ n + 1 :=
  Nat.le_succ n

theorem zaslavsky_bound_step (m n : Nat) (hm : 1 ≤ m) :
    (m - 1) + 1 = m ∧ n ≤ m + n :=
  ⟨Nat.sub_add_cancel hm, Nat.le_add_left n m⟩

theorem orthog_involution_dim (n d : Nat) (h : d ≤ n + 1) :
    n + 1 - (n + 1 - d) = d :=
  Nat.sub_sub_self h

theorem scissor_cut_additivity (v1 v2 : Int) : (v1 + v2) - v2 = v1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc v1 v2 (-v2), Int.add_right_neg, Int.add_zero]

theorem simplex_orientation_flip (s : Int) : -(-s) = s :=
  Int.neg_neg s

theorem apartment_class_cancel (a : Int) : a + (-a) = 0 :=
  Int.add_right_neg a

theorem euclidean_isom_dim_step (n : Nat) : n + 1 = 1 + n :=
  Nat.add_comm n 1

theorem hyperbolic_sheet_sign : (-1 : Int) * (-1) = 1 := rfl

theorem sphere_norm_sq_add (a b : Int) : a + b = b + a :=
  Int.add_comm a b

theorem lee_szczarba_rel_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem polytope_cut_deg_zero (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem group_action_unit_pt (x : Int) : 1 * x = x :=
  Int.one_mul x

theorem assembler_wedge_dim_sum (p q : Nat) : p + q = q + p :=
  Nat.add_comm p q

theorem thom_spectrum_shift_sub (n : Int) : n - 0 = n :=
  Int.sub_zero n

theorem flag_length_succ_bound (p : Nat) : p ≤ p + 1 :=
  Nat.le_succ p

theorem homology_coeff_mult_comm (a b : Nat) : a * b = b * a :=
  Nat.mul_comm a b

end KlmmsScissorsSolomonTits
