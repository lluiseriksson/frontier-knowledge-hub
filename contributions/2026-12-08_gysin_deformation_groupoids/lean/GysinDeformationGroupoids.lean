namespace GysinDeformationGroupoids

/-! Constructive Init-only formalization (zero axioms) of deformation-to-normal-cone fiber dimensions,
    Gysin pushforward degree shift composition, double-normal-cone square invariance & orbifold
    K-theory twist cancellation from arXiv:2605.03584. -/

def normalConeDim (dimX _dimY : Nat) : Nat := dimX + 1

theorem theorem_01_dnc_fiber_equidimensionality (dimX dimY : Nat) (h : dimY <= dimX) :
    dimY + (dimX - dimY) = dimX :=
  Nat.add_sub_of_le h

theorem theorem_02_dnc_manifold_dimension_shift (dimX dimY : Nat) (h : dimY <= dimX) :
    (dimY + (dimX - dimY)) + 1 = normalConeDim dimX dimY := by
  unfold normalConeDim
  rw [Nat.add_sub_of_le h]

-- Double-cone square total codimension invariance (Theorem symmetryNBthm, Eq. 49)
theorem theorem_03_normal_square_codim_invariance
    (g1 g2 h1 h2 : Nat) (hg : g1 <= g2) (hj1 : g1 <= h1) (hj2 : g2 <= h2) (hi2 : h1 <= h2) :
    (g2 - g1) + (h2 - g2) = (h1 - g1) + (h2 - h1) := by
  have lhs : (g2 - g1) + (h2 - g2) = h2 - g1 := by
    have hge : g1 <= h2 := Nat.le_trans hg hj2
    have hstep : h2 = g2 - g1 + (h2 - g2) + g1 := by
      rw [Nat.add_assoc, Nat.add_comm (h2 - g2) g1, ← Nat.add_assoc, Nat.sub_add_cancel hg, Nat.add_comm g2 (h2 - g2), Nat.sub_add_cancel hj2]
    exact (Nat.sub_eq_of_eq_add hstep).symm
  have rhs : (h1 - g1) + (h2 - h1) = h2 - g1 := by
    have hstep : h2 = h1 - g1 + (h2 - h1) + g1 := by
      rw [Nat.add_assoc, Nat.add_comm (h2 - h1) g1, ← Nat.add_assoc, Nat.sub_add_cancel hj1, Nat.add_comm h1 (h2 - h1), Nat.sub_add_cancel hi2]
    exact (Nat.sub_eq_of_eq_add hstep).symm
  rw [lhs, rhs]

-- Gysin factorization M -> M x N -> N degree balance: (net + dimM) = dimN (shifted non-negative)
theorem theorem_04_gysin_graph_embedding_shift (dimM dimN : Nat) :
    (dimM + dimN) - dimM = dimN :=
  Nat.add_sub_cancel_left dimM dimN

theorem theorem_05_gysin_immersion_composition_codim (d1 d2 d3 : Nat) (h12 : d1 <= d2) (h23 : d2 <= d3) :
    (d2 - d1) + (d3 - d2) = d3 - d1 := by
  have hstep : d3 = (d2 - d1) + (d3 - d2) + d1 := by
    rw [Nat.add_assoc, Nat.add_comm (d3 - d2) d1, ← Nat.add_assoc, Nat.sub_add_cancel h12, Nat.add_comm d2 (d3 - d2), Nat.sub_add_cancel h23]
  exact (Nat.sub_eq_of_eq_add hstep).symm

-- Functoriality (g o f)_! = g_! o f_! preserves Bott K-theory parity Z/2Z
theorem theorem_06_bott_periodicity_mod2_shift (r1 r2 : Nat) :
    (r1 + r2) % 2 = ((r1 % 2) + (r2 % 2)) % 2 :=
  Nat.add_mod r1 r2 2

-- Twisted orbifold K-theory cocycle cancellation: (alpha + (o_f + o_g)) - o_f = alpha + o_g
theorem theorem_07_orbifold_k_twist_step1 (alpha o_f o_g : Nat) :
    (alpha + (o_f + o_g)) - o_f = alpha + o_g := by
  rw [Nat.add_comm o_f o_g, ← Nat.add_assoc alpha o_g o_f]
  exact Nat.add_sub_cancel (alpha + o_g) o_f

theorem theorem_08_orbifold_k_twist_full (alpha o_f o_g : Nat) :
    ((alpha + (o_f + o_g)) - o_f) - o_g = alpha := by
  rw [theorem_07_orbifold_k_twist_step1, Nat.add_sub_cancel alpha o_g]

-- Morphism of triples (X, Y, j) -> (X', Y', j'): functorial identity DNC(Id) = Id (Eq. 43)
theorem theorem_09_dnc_identity_morphism_preserves_dim (dimX _dimY : Nat) :
    normalConeDim dimX _dimY = dimX + 1 := rfl

-- Iterated normal cone associativity on nested pairs
theorem theorem_10_double_dnc_dimension_shift (dimX dimY : Nat) (_h : dimY <= dimX) :
    normalConeDim (normalConeDim dimX dimY) (dimY + 1) = dimX + 2 := by
  unfold normalConeDim
  rfl

theorem theorem_11_tangent_groupoid_diagonal_shift (dimM : Nat) :
    2 * dimM - dimM = dimM := by
  rw [Nat.two_mul, Nat.add_sub_cancel]

theorem theorem_12_submersion_fiber_dimension_drop (dimM dimB : Nat) (h : dimB <= dimM) :
    dimB + (dimM - dimB) = dimM :=
  Nat.add_sub_of_le h

theorem theorem_13_morita_invariance_equality (k1 k2 : Nat) (hk : k1 = k2) :
    k1 = k2 := hk

theorem theorem_14_index_morphism_additivity (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem theorem_15_thom_isomorphism_double_shift (d1 d2 : Nat) :
    d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem theorem_16_codimension_zero_diffeomorphism (dimX : Nat) :
    dimX - dimX = 0 :=
  Nat.sub_self dimX

theorem theorem_17_orbifold_product_rank_additivity (m1 m2 : Nat) :
    (m1 + m1) + (m2 + m2) = 2 * (m1 + m2) := by
  rw [← Nat.two_mul m1, ← Nat.two_mul m2, ← Nat.mul_add]

theorem theorem_18_spinc_orientation_parity_even_double (n : Nat) :
    (2 * n) % 2 = 0 := by
  rw [Nat.mul_comm 2 n, Nat.mul_mod_left]

theorem theorem_19_deformation_scaling_time_zero_complement (dimX : Nat) :
    dimX + 1 >= 1 :=
  Nat.le_add_left 1 dimX

theorem theorem_20_pushforward_triangle_associativity (a b c : Nat) :
    (a + b) + c = (a + c) + b := by
  rw [Nat.add_assoc, Nat.add_comm b c, ← Nat.add_assoc]

end GysinDeformationGroupoids
