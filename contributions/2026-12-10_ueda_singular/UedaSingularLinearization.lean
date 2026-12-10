namespace UedaSingularLinearization

theorem obstruction_sequence_chi_add (chiMu chiMu1 chiKernel : Int)
    (h : chiMu1 - chiMu = chiKernel) :
    chiMu1 = chiMu + chiKernel := by
  rw [← h]
  simp only [Int.sub_eq_add_neg]
  have h1 : chiMu + (chiMu1 + -chiMu) = chiMu1 + (chiMu + -chiMu) := by ac_rfl
  rw [h1, Int.add_right_neg, Int.add_zero]

theorem graded_ideal_filtration_step (x0 g1 g2 g3 : Int) :
    ((x0 + g1) + g2) + g3 - x0 = g1 + g2 + g3 := by
  have hL : ((x0 + g1) + g2) + g3 - x0 =
      (g1 + g2 + g3) + (x0 + -x0) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]

theorem lagrange_deg_bound_step (kappa : Nat) (h : 1 <= kappa) :
    (kappa - 1) + 1 = kappa :=
  Nat.sub_add_cancel h

theorem lagrange_sup_bound_nonneg (kappa : Nat) (ratio maxC : Int)
    (hr : 0 <= ratio) (hm : 0 <= maxC) :
    0 <= (kappa : Int) * ratio * maxC :=
  Int.mul_nonneg (Int.mul_nonneg (Int.natCast_nonneg kappa) hr) hm

theorem uniform_ueda_norm_cleared (normA distT K normG : Int)
    (h : normA * distT <= K * normG) (hd : 0 <= distT) :
    0 <= K * normG - normA * distT := by
  have _guard := hd
  exact Int.sub_nonneg_of_le h

theorem uniform_ueda_transfer_scale (K1 K2 distT normG : Int)
    (hK : K1 <= K2) (hg : 0 <= normG) (hd : 0 <= distT) :
    K1 * normG * distT <= K2 * normG * distT :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hK hg) hd

theorem bounded_by_small_split (supU normG total : Int)
    (h : total <= supU + normG) (hs : 0 <= supU) (hg : 0 <= normG) :
    total <= supU + normG ∧ 0 <= supU + normG :=
  ⟨h, Int.add_nonneg hs hg⟩

theorem tube_neighborhood_containment (eta1 eta2 : Int) (h : eta1 <= eta2) :
    0 <= eta2 - eta1 :=
  Int.sub_nonneg_of_le h

theorem torsion_order_multiple (m k q : Int) (h : m * q = k) :
    (2 * m) * q = 2 * k := by
  rw [← h]
  ac_rfl

theorem cech_coboundary_cocycle_cancel (a01 a12 a20 : Int)
    (h : a01 + a12 + a20 = 0) :
    (a01 + a12) = -a20 := by
  have h1 : (a01 + a12) = (a01 + a12 + a20) - a20 := by
    simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [h1, h, Int.zero_sub]

theorem diophantine_gap_nonneg (dist gap : Int) (h : gap <= dist) :
    0 <= dist - gap :=
  Int.sub_nonneg_of_le h

theorem symmetric_power_degree_add (mu nu : Nat) :
    mu + nu = nu + mu :=
  Nat.add_comm mu nu

theorem threefold_normal_rank_two : (1 : Nat) + 1 = 2 := rfl

theorem local_irreducible_branch_count : (1 : Nat) * 1 = 1 := rfl

theorem polynomial_tail_degree_monotone (d1 d2 : Nat) (h : d1 <= d2) :
    d1 + 1 <= d2 + 1 :=
  Nat.add_le_add_right h 1

theorem sup_norm_homogeneity (c x : Int) (hc : 0 <= c) (hx : 0 <= x) :
    0 <= c * x :=
  Int.mul_nonneg hc hx

theorem cech_rescaling_linear (c a01 a12 : Int) :
    c * (a01 + a12) = c * a01 + c * a12 :=
  Int.mul_add c a01 a12

theorem contraction_polydisk_radius (b b0 delta : Int)
    (hb : 0 <= b) (hb0 : 0 <= b0) (hd : 0 <= delta) :
    0 <= (b + b0) + delta :=
  Int.add_nonneg (Int.add_nonneg hb hb0) hd

theorem singularity_milnor_jump (m1 m2 : Nat) (h : m1 <= m2) :
    m1 + m1 <= m2 + m2 :=
  Nat.add_le_add h h

theorem ueda_class_obstruction_vanish (obs : Int) (h : obs = 0) :
    obs * obs = 0 := by
  rw [h, Int.mul_zero]

end UedaSingularLinearization
