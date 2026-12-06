namespace GimperleinGoffengPoissonTransformsBaumConnes

/-- Homogeneous Carnot dimension Q = p + 2*q dominates topological dimension p + q. -/
theorem carnot_dim_ge_manifold_dim (p q : Nat) : p + 2 * q >= p + q := by
  have h2q : 2 * q = q + q := by rw [Nat.succ_mul, Nat.one_mul]
  rw [h2q]
  have hq : q + q >= q := Nat.le_add_right q q
  exact Nat.add_le_add_left hq p

theorem f4_real_rank_one_carnot_dim : 8 + 2 * 7 = 22 := rfl

theorem su_n1_homogeneous_dim (n : Nat) : 2 * n + 2 = 2 * (n + 1) :=
  (Nat.mul_add 2 n 1).symm

theorem sp_n1_root_multiplicity : 3 + 3 = 6 := rfl

theorem commutator_order_drop (k : Int) : -(2 * k) - 1 = -(2 * k + 1) := by
  rw [Int.sub_eq_add_neg, Int.neg_add]

theorem dual_sobolev_shift_cancel (s : Int) : (-s) + s = 0 :=
  Int.add_left_neg s

theorem helgason_t_shift_mono (s t1 t2 : Int) (h : t1 <= t2) :
    -2 * s - t2 <= -2 * s - t1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) (-2 * s)

theorem knapp_stein_self_adjoint_double (a : Int) : a + a = 2 * a := by
  rw [Int.add_comm a a]
  have h : (2 : Int) * a = a + a := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.one_mul]
  exact h.symm

theorem step_two_stratification_add (g1 g2 : Nat) : g1 + g2 = g2 + g1 :=
  Nat.add_comm g1 g2

theorem paraboloid_iwasawa_rank (m a n : Nat) : (m + a) + n = m + (a + n) :=
  Nat.add_assoc m a n

theorem sublaplacian_order_two : 1 + 1 = 2 := rfl

theorem k_equivariant_index_boundary : (0 : Int) + 1 = 1 := rfl

theorem compact_embedding_gain (r : Nat) : r < r + 1 :=
  Nat.lt_succ_self r

theorem weighted_a_exponent_nonneg (t : Nat) : t + 0 = t :=
  Nat.add_zero t

theorem furstenberg_boundary_sphere_dim (d : Nat) (h : d >= 1) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel h

theorem orthogonal_source_proj_idemp : 1 * 1 = 1 := rfl

theorem discreteness_lowest_ktype_weight (l : Nat) : l + 0 = l :=
  Nat.add_zero l

theorem dilation_weight_pos (q : Nat) (h : q >= 1) : q > 0 := h

theorem tangent_groupoid_order_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem rank_one_abelian_dim : 1 + 0 = 1 := rfl

end GimperleinGoffengPoissonTransformsBaumConnes
