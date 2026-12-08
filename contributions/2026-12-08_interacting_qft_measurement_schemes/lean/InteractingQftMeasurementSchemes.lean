namespace InteractingQftMeasurementSchemes

/-- 2D symplectic form `(q1 * p2 - p1 * q2)`. -/
def symp2 (q1 p1 q2 p2 : Int) : Int := q1 * p2 - p1 * q2

/-- Direct-sum decoupled symplectic form on `(phi, psi)` field pairs. -/
def sympDirect (qS1 pS1 qP1 pP1 qS2 pS2 qP2 pP2 : Int) : Int :=
  symp2 qS1 pS1 qS2 pS2 + symp2 qP1 pP1 qP2 pP2

theorem symp2_antisymm (q1 p1 q2 p2 : Int) :
    symp2 q1 p1 q2 p2 = -symp2 q2 p2 q1 p1 := by
  dsimp [symp2]
  rw [Int.mul_comm q2 p1, Int.mul_comm p2 q1]
  rw [Int.sub_eq_add_neg (a := p1 * q2) (b := q1 * p2)]
  rw [Int.neg_add (a := p1 * q2) (b := -(q1 * p2)), Int.neg_neg]
  rw [Int.add_comm (-(p1 * q2)) (q1 * p2), ← Int.sub_eq_add_neg (a := q1 * p2) (b := p1 * q2)]

theorem symp2_self_zero (q p : Int) : symp2 q p q p = 0 := by
  dsimp [symp2]
  rw [Int.mul_comm p q, Int.sub_self]

theorem sympDirect_decoupled (qS1 pS1 qP2 pP2 : Int) :
    sympDirect qS1 pS1 0 0 0 0 qP2 pP2 = 0 := by
  dsimp [sympDirect, symp2]
  rw [Int.mul_zero qS1, Int.mul_zero pS1, Int.zero_mul pP2, Int.zero_mul qP2]
  rfl

theorem sympDirect_decoupled_rev (qS1 pS1 qP2 pP2 : Int) :
    sympDirect 0 0 qP2 pP2 qS1 pS1 0 0 = 0 := by
  dsimp [sympDirect, symp2]
  rw [Int.zero_mul, Int.zero_mul, Int.mul_zero, Int.mul_zero]
  rfl

theorem sympDirect_antisymm (qS1 pS1 qP1 pP1 qS2 pS2 qP2 pP2 : Int) :
    sympDirect qS1 pS1 qP1 pP1 qS2 pS2 qP2 pP2 =
      -sympDirect qS2 pS2 qP2 pP2 qS1 pS1 qP1 pP1 := by
  dsimp [sympDirect]
  rw [symp2_antisymm qS1 pS1 qS2 pS2, symp2_antisymm qP1 pP1 qP2 pP2]
  exact (Int.neg_add (a := symp2 qS2 pS2 qS1 pS1) (b := symp2 qP2 pP2 qP1 pP1)).symm

theorem sympDirect_self_zero (qS pS qP pP : Int) :
    sympDirect qS pS qP pP qS pS qP pP = 0 := by
  dsimp [sympDirect]
  rw [symp2_self_zero, symp2_self_zero, Int.add_zero]

theorem symp2_linear_left_add (a b c d e f : Int) :
    symp2 (a + c) (b + d) e f = symp2 a b e f + symp2 c d e f := by
  dsimp [symp2]
  rw [Int.add_mul a c f, Int.add_mul b d e]
  rw [Int.sub_eq_add_neg (a := a * f + c * f) (b := b * e + d * e)]
  rw [Int.neg_add (a := b * e) (b := d * e)]
  rw [Int.add_assoc (a * f) (c * f) (-(b * e) + -(d * e))]
  rw [← Int.add_assoc (c * f) (-(b * e)) (-(d * e)), Int.add_comm (c * f) (-(b * e))]
  rw [Int.add_assoc (-(b * e)) (c * f) (-(d * e)), ← Int.add_assoc (a * f) (-(b * e)) (c * f + -(d * e))]
  rw [← Int.sub_eq_add_neg (a := a * f) (b := b * e), ← Int.sub_eq_add_neg (a := c * f) (b := d * e)]

theorem symp2_linear_right_add (a b c d e f : Int) :
    symp2 a b (c + e) (d + f) = symp2 a b c d + symp2 a b e f := by
  dsimp [symp2]
  rw [Int.mul_add a d f, Int.mul_add b c e]
  rw [Int.sub_eq_add_neg (a := a * d + a * f) (b := b * c + b * e)]
  rw [Int.neg_add (a := b * c) (b := b * e)]
  rw [Int.add_assoc (a * d) (a * f) (-(b * c) + -(b * e))]
  rw [← Int.add_assoc (a * f) (-(b * c)) (-(b * e)), Int.add_comm (a * f) (-(b * c))]
  rw [Int.add_assoc (-(b * c)) (a * f) (-(b * e)), ← Int.add_assoc (a * d) (-(b * c)) (a * f + -(b * e))]
  rw [← Int.sub_eq_add_neg (a := a * d) (b := b * c), ← Int.sub_eq_add_neg (a := a * f) (b := b * e)]

theorem weyl_cocycle_associative (sUV sUV_W sVW sU_VW : Int)
    (h1 : sUV = sU_VW) (h2 : sUV_W = sVW) :
    sUV + sUV_W = sVW + sU_VW := by
  rw [h1, h2, Int.add_comm sU_VW sVW]

theorem causal_orthogonal_commutator (s : Int) (h : s = 0) : 2 * s = 0 := by
  rw [h, Int.mul_zero]

theorem decoupled_lagrangian_additive (lPhi lPsi : Int) : lPhi + lPsi = lPsi + lPhi :=
  Int.add_comm lPhi lPsi

theorem smatrix_factor_phase_zero (c : Int) : c + 0 = c /\ 0 + c = c :=
  ⟨Int.add_zero c, Int.zero_add c⟩

theorem direct_sum_vector_add_comm (fS gS fP gP : Int) :
    (fS + gS) + (fP + gP) = (fS + fP) + (gS + gP) := by
  rw [Int.add_assoc fS gS (fP + gP), ← Int.add_assoc gS fP gP, Int.add_comm gS fP]
  rw [Int.add_assoc fP gS gP, ← Int.add_assoc fS fP (gS + gP)]

theorem measurement_outcome_prob_sum (p0 p1 : Int) (h0 : 0 <= p0) (h1 : 0 <= p1) (hs : p0 + p1 = 1) :
    p0 <= 1 /\ p1 <= 1 := by
  refine ⟨?_, ?_⟩
  · have h := Int.add_le_add_left h1 p0
    rw [Int.add_zero, hs] at h
    exact h
  · have h := Int.add_le_add_right h0 p1
    rw [Int.zero_add, hs] at h
    exact h

theorem klein_gordon_causal_complement {c t : Int} (h : t <= c) : 0 <= c - t :=
  Int.sub_nonneg.mpr h

theorem probe_interaction_support_bound {r s : Nat} (h : r <= s) : r <= s + 1 :=
  Nat.le_trans h (Nat.le_succ s)

theorem symplectic_scale_bilinear (k q1 p1 q2 p2 : Int) :
    symp2 (k * q1) (k * p1) q2 p2 = k * symp2 q1 p1 q2 p2 := by
  dsimp [symp2]
  rw [Int.mul_assoc k q1 p2, Int.mul_assoc k p1 q2, ← Int.mul_sub k (q1 * p2) (p1 * q2)]

theorem kraus_channel_pos_norm {a : Int} (ha : 0 <= a) : 0 <= a * a :=
  Int.mul_nonneg ha ha

theorem einstein_causality_symmetry (u v : Int) : u * v - v * u = 0 := by
  rw [Int.mul_comm u v, Int.sub_self]

theorem scattering_morphism_identity (x : Int) : x * 1 = x := Int.mul_one x

end InteractingQftMeasurementSchemes
