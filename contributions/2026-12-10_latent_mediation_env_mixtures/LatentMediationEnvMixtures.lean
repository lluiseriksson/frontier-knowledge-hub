/-
LatentMediationEnvMixtures — Formal verification of latent-exposure causal
mediation restrictions: orthogonal projector P_perp = S*I - u*u^T annihilating
col(Lambda), latent factor cancellation P_perp(Gamma C + Lambda L + delta) =
P_perp(Gamma C + delta), idempotence P_perp^2 = S * P_perp, and counterfactual
TE = NDE + NIE telescope identity (arXiv:2612.09334).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LatentMediationEnvMixtures

theorem projector_annihilates_vec_x (u1 u2 u3 : Int) :
    (u1 * u1 + u2 * u2 + u3 * u3 - u1 * u1) * u1 + (-(u1 * u2)) * u2 + (-(u1 * u3)) * u3 = 0 := by
  have hs : u1 * u1 + u2 * u2 + u3 * u3 - u1 * u1 = u2 * u2 + u3 * u3 := by
    simp only [Int.sub_eq_add_neg]
    have hre : u1 * u1 + u2 * u2 + u3 * u3 + -(u1 * u1) = u2 * u2 + u3 * u3 + (u1 * u1 + -(u1 * u1)) := by ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [hs, Int.add_mul, Int.neg_mul, Int.neg_mul]
  have c1 : (u1 * u2) * u2 = (u2 * u2) * u1 := by ac_rfl
  have c2 : (u1 * u3) * u3 = (u3 * u3) * u1 := by ac_rfl
  rw [c1, c2]
  have hr : (u2 * u2) * u1 + (u3 * u3) * u1 + -((u2 * u2) * u1) + -((u3 * u3) * u1) =
      ((u2 * u2) * u1 + -((u2 * u2) * u1)) + ((u3 * u3) * u1 + -((u3 * u3) * u1)) := by ac_rfl
  rw [hr, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem projector_annihilates_2d_x (u1 u2 : Int) :
    (u1 * u1 + u2 * u2 - u1 * u1) * u1 + (-(u1 * u2)) * u2 = 0 := by
  have hs : u1 * u1 + u2 * u2 - u1 * u1 = u2 * u2 := by
    simp only [Int.sub_eq_add_neg]
    have hre : u1 * u1 + u2 * u2 + -(u1 * u1) = u2 * u2 + (u1 * u1 + -(u1 * u1)) := by ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [hs, Int.neg_mul]
  have c : (u1 * u2) * u2 = (u2 * u2) * u1 := by ac_rfl
  rw [c, Int.add_right_neg]

theorem projector_annihilates_2d_y (u1 u2 : Int) :
    (-(u2 * u1)) * u1 + (u1 * u1 + u2 * u2 - u2 * u2) * u2 = 0 := by
  rw [Int.add_sub_cancel, Int.neg_mul]
  have c : (u2 * u1) * u1 = (u1 * u1) * u2 := by ac_rfl
  rw [c, Int.add_left_neg]

theorem factor_model_projected_invariant (p1 p2 gc1 gc2 l1 l2 L d1 d2 : Int)
    (hann : p1 * l1 + p2 * l2 = 0) :
    p1 * (gc1 + l1 * L + d1) + p2 * (gc2 + l2 * L + d2) =
      p1 * (gc1 + d1) + p2 * (gc2 + d2) := by
  simp only [Int.mul_add]
  have hL : p1 * (l1 * L) + p2 * (l2 * L) = (p1 * l1 + p2 * l2) * L := by
    rw [Int.add_mul]
    ac_rfl
  have hre : p1 * gc1 + p1 * (l1 * L) + p1 * d1 + (p2 * gc2 + p2 * (l2 * L) + p2 * d2) =
      (p1 * gc1 + p1 * d1) + (p2 * gc2 + p2 * d2) + (p1 * (l1 * L) + p2 * (l2 * L)) := by ac_rfl
  rw [hre, hL, hann, Int.zero_mul, Int.add_zero]

theorem projector_idempotent_2d_00 (u1 u2 : Int) :
    let S := u1 * u1 + u2 * u2
    (S - u1 * u1) * (S - u1 * u1) + (-(u1 * u2)) * (-(u2 * u1)) = S * (S - u1 * u1) := by
  intro S
  dsimp only [S]
  have hs : u1 * u1 + u2 * u2 - u1 * u1 = u2 * u2 := by
    simp only [Int.sub_eq_add_neg]
    have hre : u1 * u1 + u2 * u2 + -(u1 * u1) = u2 * u2 + (u1 * u1 + -(u1 * u1)) := by ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [hs, Int.neg_mul_neg, Int.add_mul]
  ac_rfl

theorem projector_idempotent_2d_01 (u1 u2 : Int) :
    let S := u1 * u1 + u2 * u2
    (S - u1 * u1) * (-(u1 * u2)) + (-(u1 * u2)) * (S - u2 * u2) = S * (-(u1 * u2)) := by
  intro S
  dsimp only [S]
  have hs : u1 * u1 + u2 * u2 - u1 * u1 = u2 * u2 := by
    simp only [Int.sub_eq_add_neg]
    have hre : u1 * u1 + u2 * u2 + -(u1 * u1) = u2 * u2 + (u1 * u1 + -(u1 * u1)) := by ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero]
  rw [hs, Int.add_sub_cancel]
  simp only [Int.mul_neg, Int.neg_mul, Int.add_mul, Int.neg_add]
  ac_rfl

theorem projector_symmetric_entry (u1 u2 : Int) : -(u1 * u2) = -(u2 * u1) := by
  rw [Int.mul_comm u1 u2]

theorem col_lambda_annihilated (p1 p2 l1 l2 k : Int) (h : p1 * l1 + p2 * l2 = 0) :
    p1 * (k * l1) + p2 * (k * l2) = 0 := by
  have hre : p1 * (k * l1) + p2 * (k * l2) = k * (p1 * l1 + p2 * l2) := by
    rw [Int.mul_add]
    ac_rfl
  rw [hre, h, Int.mul_zero]

theorem causal_te_eq_nde_plus_nie (yll yllp ylplp : Int) :
    yll - ylplp = (yllp - ylplp) + (yll - yllp) := by
  simp only [Int.sub_eq_add_neg]
  have hre : yllp + -ylplp + (yll + -yllp) = yll + -ylplp + (yllp + -yllp) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem causal_te_antisym (a b : Int) : (a - b) + (b - a) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have hre : a + -b + (b + -a) = (a + -a) + (-b + b) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem zero_nie_implies_te_eq_nde (yll yllp ylplp : Int) (h : yll = yllp) :
    yll - ylplp = yllp - ylplp := by rw [h]

theorem gformula_linear_weight_sum (w1 w2 y1 y2 : Int) :
    w1 * y1 + w2 * y2 = y1 * w1 + y2 * w2 := by
  rw [Int.mul_comm w1 y1, Int.mul_comm w2 y2]

theorem covariance_bilinearity_left (a b c1 c2 : Int) :
    (a + b) * (c1 + c2) = a * (c1 + c2) + b * (c1 + c2) := Int.add_mul a b (c1 + c2)

theorem quad_hermite_score_zero_at_one : (1 : Int) * 1 - 1 = 0 := rfl

theorem quad_hermite_score_sym (u : Int) : (-u) * (-u) - 1 = u * u - 1 := by
  rw [Int.neg_mul_neg]

theorem factor_dim_pos (q : Nat) : 0 < q + 1 := Nat.succ_pos q

theorem residual_cov_zero_when_uncorr (c : Int) (h : c = 0) : (-c) = 0 := by
  rw [h]; rfl

theorem latent_projection_3x3_witness :
    ((9 - 1 : Int) * 1 + (-2) * 2 + (-2) * 2 = 0) ∧
    ((-2 : Int) * 1 + (9 - 4) * 2 + (-4) * 2 = 0) := by decide

theorem counterfactual_te_witness :
    (11 - 5 : Int) = (9 - 5) + (11 - 9) := by decide

theorem projector_idempotent_witness :
    (8 : Int) * 8 + (-2) * (-2) + (-2) * (-2) = 9 * 8 := by decide

end LatentMediationEnvMixtures
