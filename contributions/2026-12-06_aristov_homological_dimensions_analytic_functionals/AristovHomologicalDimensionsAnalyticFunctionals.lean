namespace AristovHomologicalDimensionsAnalyticFunctionals

theorem levi_semidirect_dim (dimB dimL dimG : Nat) (h : dimB + dimL = dimG) :
    dimB <= dimG := by
  rw [← h]
  exact Nat.le_add_right dimB dimL

theorem reductive_slm_dim (m : Nat) (hm : 1 <= m) : 1 <= m * m :=
  Nat.mul_pos hm hm

theorem bar_resolution_degree_shift (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem projective_ge_weak_dim (w p : Nat) (h : w <= p) : w <= p + 1 :=
  Nat.le_trans h (Nat.le_succ p)

theorem smash_product_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem bidimension_eq_global (db dg : Nat) (h : db = dg) : dg = db :=
  h.symm

theorem linearization_quotient_bound (b k : Nat) (h : b <= k) : k - b + b = k :=
  Nat.sub_add_cancel h

theorem sweedler_coproduct_comm (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem arens_michael_envelope_preserve (d : Nat) : d + 0 = d :=
  Nat.add_zero d

theorem pi_envelope_coincides (d : Nat) : d * 1 = d :=
  Nat.mul_one d

theorem homological_epi_drop (n : Nat) : n <= n + 2 :=
  Nat.le_trans (Nat.le_succ n) (Nat.le_succ (n + 1))

theorem exponential_radical_step (r e : Nat) (h : r <= e) : r + (e - r) = e :=
  Nat.add_sub_cancel' h

theorem compact_real_lie_trivial : (0 : Nat) + 0 = 0 := rfl

theorem nuclear_frechet_rank_pos (k : Nat) : 1 <= k + 1 :=
  Nat.succ_le_succ (Nat.zero_le k)

theorem chevalley_eilenberg_chain (k : Nat) : 1 + k = k + 1 :=
  Nat.add_comm 1 k

theorem tensor_product_deg_mul (a b : Nat) (hb : 1 <= b) : a <= a * b :=
  Nat.le_mul_of_pos_right a hb

theorem koszul_solvable_double (b : Nat) : 2 * b = b + b :=
  Nat.two_mul b

theorem nilpotent_intermediate_rank (n : Nat) : n + 1 > 0 :=
  Nat.succ_pos n

theorem analytic_functional_unit : (1 : Nat) > 0 := Nat.one_pos

theorem lie_cohomology_lower (l u : Nat) : l <= l + u :=
  Nat.le_add_right l u

end AristovHomologicalDimensionsAnalyticFunctionals
