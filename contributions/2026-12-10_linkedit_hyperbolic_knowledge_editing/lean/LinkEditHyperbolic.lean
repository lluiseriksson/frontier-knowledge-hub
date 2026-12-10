-- Constructive Init-only formalization for arXiv:2612.09853 (LinkEdit Hyperbolic Knowledge Editing)

namespace LinkEditHyperbolic

def dot2 (a1 a2 b1 b2 : Int) : Int := a1 * b1 + a2 * b2

def norm2Sq (a1 a2 : Int) : Int := a1 * a1 + a2 * a2

theorem dot2_comm (a1 a2 b1 b2 : Int) : dot2 a1 a2 b1 b2 = dot2 b1 b2 a1 a2 := by
  dsimp [dot2]
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem dot2_self_eq_norm2Sq (a1 a2 : Int) : dot2 a1 a2 a1 a2 = norm2Sq a1 a2 := rfl

theorem dot2_sub_right (a1 a2 q1 q2 : Int) :
    dot2 a1 a2 (q1 - a1) (q2 - a2) + norm2Sq a1 a2 = dot2 a1 a2 q1 q2 := by
  dsimp [dot2, norm2Sq]
  rw [Int.mul_sub, Int.mul_sub]
  simp only [Int.sub_eq_add_neg]
  have hs : a1 * q1 + -(a1 * a1) + (a2 * q2 + -(a2 * a2)) + (a1 * a1 + a2 * a2) =
      (a1 * q1 + a2 * q2) + ((a1 * a1 + -(a1 * a1)) + (a2 * a2 + -(a2 * a2))) := by ac_rfl
  rw [hs, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem radial_collinear_cs_zero (k u1 u2 : Int) :
    dot2 (k * u1) (k * u2) u1 u2 * dot2 (k * u1) (k * u2) u1 u2 =
      norm2Sq (k * u1) (k * u2) * norm2Sq u1 u2 := by
  dsimp [dot2, norm2Sq]
  have hL : k * u1 * u1 + k * u2 * u2 = k * (u1 * u1 + u2 * u2) := by
    rw [Int.mul_add]
    have c1 : k * u1 * u1 = k * (u1 * u1) := Int.mul_assoc k u1 u1
    have c2 : k * u2 * u2 = k * (u2 * u2) := Int.mul_assoc k u2 u2
    rw [c1, c2]
  have hR : k * u1 * (k * u1) + k * u2 * (k * u2) = (k * k) * (u1 * u1 + u2 * u2) := by
    have c1 : k * u1 * (k * u1) = k * k * (u1 * u1) := by ac_rfl
    have c2 : k * u2 * (k * u2) = k * k * (u2 * u2) := by ac_rfl
    rw [c1, c2, ← Int.mul_add]
  rw [hL, hR]
  ac_rfl

theorem cauchy_schwarz_lagrange_diff (a1 a2 b1 b2 : Int) :
    norm2Sq a1 a2 * norm2Sq b1 b2 - dot2 a1 a2 b1 b2 * dot2 a1 a2 b1 b2 =
      (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
  dsimp [norm2Sq, dot2]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg]
  have c1 : a1 * b1 * (a2 * b2) = a1 * b2 * (a2 * b1) := by ac_rfl
  have c2 : a2 * b2 * (a1 * b1) = a1 * b2 * (a2 * b1) := by ac_rfl
  have c3 : a1 * a1 * (b2 * b2) = a1 * b2 * (a1 * b2) := by ac_rfl
  have c4 : a2 * a2 * (b1 * b1) = a2 * b1 * (a2 * b1) := by ac_rfl
  have c5 : a1 * a1 * (b1 * b1) = a1 * b1 * (a1 * b1) := by ac_rfl
  have c6 : a2 * a2 * (b2 * b2) = a2 * b2 * (a2 * b2) := by ac_rfl
  have c7 : a2 * b1 * (a1 * b2) = a1 * b2 * (a2 * b1) := by ac_rfl
  rw [c1, c2, c3, c4, c5, c6, c7]
  refine Eq.trans (b := (a1 * b2 * (a1 * b2) + -(a1 * b2 * (a2 * b1)) + -(a1 * b2 * (a2 * b1)) +
      a2 * b1 * (a2 * b1)) +
      ((a1 * b1 * (a1 * b1) + -(a1 * b1 * (a1 * b1))) +
       (a2 * b2 * (a2 * b2) + -(a2 * b2 * (a2 * b2))))) ?_ ?_
  · ac_rfl
  · rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
    ac_rfl

theorem cone_aperture_monotone (K1 K2 : Int) (hK : 0 <= K1) (h12 : K1 <= K2) :
    K1 * K1 <= K2 * K2 :=
  Int.mul_le_mul h12 h12 hK (Int.le_trans hK h12)

theorem cone_valid_margin (lhs na2 K2 nq2 : Int) (h : (na2 - K2) * nq2 <= lhs) :
    0 <= lhs - (na2 - K2) * nq2 :=
  Int.sub_nonneg.mpr h

theorem prob_weight_upper_bound (a s : Int) (ha : 0 <= a) (hs : 0 <= s) :
    1 - a * s <= 1 := by
  have hm := Int.neg_nonpos_of_nonneg (Int.mul_nonneg ha hs)
  have h1 := Int.add_le_add_left hm 1
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at h1
  exact h1

theorem prob_weight_lower_bound (a s : Int) (h : a * s <= 1) : 0 <= 1 - a * s :=
  Int.sub_nonneg.mpr h

theorem sem_gate_numerator_le_denom (E beta : Int) (hE : 0 <= E) :
    beta <= E + beta := by
  have h1 := Int.add_le_add_right hE beta
  rw [Int.zero_add] at h1
  exact h1

theorem sem_gate_gap_eq_energy (E beta : Int) : (E + beta) - beta = E := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem weight_prod_nonneg (m wp ws : Int) (hm : 0 <= m) (hp : 0 <= wp) (hs : 0 <= ws) :
    0 <= m * wp * ws :=
  Int.mul_nonneg (Int.mul_nonneg hm hp) hs

theorem opsd_denom_pos (sumW eps : Int) (hw : 0 <= sumW) (he : 0 < eps) :
    0 < sumW + eps :=
  Int.add_pos_of_nonneg_of_pos hw he

theorem opsd_weighted_loss_bound (w l Lmax : Int) (hw : 0 <= w) (hl : l <= Lmax) :
    w * l <= w * Lmax :=
  Int.mul_le_mul_of_nonneg_left hl hw

theorem sample_entailment_in_cone : (1 : Int) >= (1 - 1) * 1 := by decide

theorem sample_entailment_out_cone : (0 : Int) < 3 * 2 := by decide

theorem pythagorean_norm_unit : norm2Sq 3 4 = 25 := rfl

theorem parallel_dot_positive : dot2 3 4 3 4 = 25 := rfl

theorem ortho_dot_zero : dot2 3 4 (-4) 3 = 0 := by decide

theorem semantic_mask_zero (w : Int) : 0 * w = 0 := Int.zero_mul w

#print axioms dot2_sub_right
#print axioms cauchy_schwarz_lagrange_diff
#print axioms opsd_denom_pos

end LinkEditHyperbolic
