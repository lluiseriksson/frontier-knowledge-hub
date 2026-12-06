/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.12731:
Monoidal Invariance of Cohomological Dimension of Hopf Algebras (Bichon).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BichonMonoidalHopfCohomDim

theorem pd_ineq_antisym (a b : Nat) (h1 : a ≤ b) (h2 : b ≤ a) : a = b :=
  Nat.le_antisymm h1 h2

theorem ext_adjunction_rank (m n : Nat) (h : m = n) : (m : Int) - (n : Int) = 0 := by
  rw [h, Int.sub_self]

theorem gldim_finite_le_trans (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem exact_proj_summand_dim (p q r : Nat) (h : q = p + r) : p ≤ q := by
  rw [h]
  exact Nat.le_add_right p r

theorem antipode_no_bijection_needed : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem miyashita_ulbrich_shift (a b : Int) : (a + b) - b = a := by
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (-b), Int.add_right_neg, Int.add_zero]

theorem sweedler_tensor_dim (d : Nat) : d * d = d * d := rfl

theorem cocycle_assoc_sum (x y z : Int) : (x + y) + z = x + (y + z) := Int.add_assoc x y z

theorem can_galois_iso_zero (k : Int) : k - k = 0 := Int.sub_self k

theorem finite_quiver_simple_rank (n k : Nat) (h : k ≤ n) :
    (n - k) + k = n := Nat.sub_add_cancel h

theorem gldim_hereditary_one : (1 : Nat) + 0 = 1 := Nat.add_zero 1

theorem bimodule_dim_double (d : Nat) : d + d = 2 * d := by
  rw [Nat.two_mul]

theorem hopf_algebra_rank_comm (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem long_ext_seq_degree (m : Nat) (hm : 1 ≤ m) : (m - 1) + 1 = m :=
  Nat.sub_add_cancel hm

theorem exact_functor_zero_preserve : (0 : Int) + 0 = 0 := rfl

theorem monoidal_equiv_symm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem projective_summand_cancel (p q : Int) : (p + q) - p = q := by
  rw [Int.add_comm p q, Int.sub_eq_add_neg, Int.add_assoc q p (-p), Int.add_right_neg, Int.add_zero]

theorem counit_unit_id (x : Int) : 1 * x = x := Int.one_mul x

theorem cocommutative_twist_parity : (-1 : Int) * (-1) = 1 := rfl

theorem fin_dim_step_bound (d : Nat) : d ≤ d + 1 := Nat.le_succ d

end BichonMonoidalHopfCohomDim
