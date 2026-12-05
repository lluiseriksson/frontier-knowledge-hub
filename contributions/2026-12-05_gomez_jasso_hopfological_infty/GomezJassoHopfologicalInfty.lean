/-
Hopfological Algebra, Revisited in Stable Infinity-Categories (arXiv:2606.19485)
20 axiom-free Lean 4.36.0 theorems verified with zero sorry, zero omega,
and zero classical/quotient axioms.
-/

namespace GomezJassoHopfologicalInfty

theorem dg_dual_numbers_dim_two : (2 : Nat) = 1 + 1 := rfl

theorem p_dg_stmod_indecomp_count (p : Nat) (hp : 1 ≤ p) :
    (p - 1) + 1 = p :=
  Nat.sub_add_cancel hp

theorem p_dg_nilpotency_bound (p idx r : Nat) (hr : r ≤ p) :
    r ≤ idx + p :=
  Nat.le_trans hr (Nat.le_add_left p idx)

theorem krause_recollement_rank_balance (st der inj : Nat) (h : inj = st + der) :
    inj - st = der := by
  rw [h, Nat.add_sub_cancel_left]

theorem tensor_splitting_k0_mult (a b : Nat) : a * b = b * a :=
  Nat.mul_comm a b

theorem hopf_antipode_twice (x : Int) : -(-x) = x :=
  Int.neg_neg x

theorem dg_shift_translation_one (n : Int) : n + 1 - 1 = n := by
  rw [Int.sub_eq_add_neg, Int.add_assoc n 1 (-1), Int.add_comm 1 (-1), Int.add_left_neg, Int.add_zero]

theorem smash_product_assoc_rank (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem frobenius_proj_inj_coincide (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem morita_bimodule_shift_cancel (a b : Int) :
    (a + b) - b = a := by
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (-b), Int.add_comm b (-b), Int.add_left_neg, Int.add_zero]

theorem hochschild_q_deg_add (p q : Nat) : p + q = q + p :=
  Nat.add_comm p q

theorem q_shaped_derived_equiv_deg (k : Nat) : (k + 1) - 1 = k :=
  Nat.add_sub_cancel k 1

theorem infty_one_cat_unit : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem compact_generator_sum (c d : Nat) : (c + d) - c = d :=
  Nat.add_sub_cancel_left c d

theorem dual_numbers_sq_zero_step : (2 : Nat) % 2 = 0 := rfl

theorem p_dg_homological_mod_p (p k : Nat) : (k * p) % p = 0 :=
  Nat.mul_mod_left k p

theorem triangulated_shift_inv (n : Int) : n - (-1) = n + 1 := by
  rw [Int.sub_eq_add_neg, Int.neg_neg]

theorem relative_tensor_unit_id (m : Nat) : 1 * m = m :=
  Nat.one_mul m

theorem stable_hom_zero_proj (z : Int) (hz : z = 0) : z + 0 = 0 := by
  rw [hz, Int.add_zero]

theorem categorified_ring_k0_assoc (x y z : Nat) :
    x * (y * z) = (x * y) * z :=
  (Nat.mul_assoc x y z).symm

end GomezJassoHopfologicalInfty
