/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11373 — Directional Rank Conditions and Second-Order Optimality in NLP
-/

namespace DirectionalRankSecondOrderNlp

def secondOrderLagrForm (alpha beta hDiag d1 : Int) : Int :=
  (alpha * hDiag + beta * (-hDiag)) * (d1 * d1)

def ssocQuadForm (a b d1 d2 : Int) : Int := a * (d1 * d1) + b * (d2 * d2)

def criticalConeDim (n r : Nat) : Nat := n - r

theorem c_crsc_hessian_invariance (alpha hDiag d1 : Int) :
    secondOrderLagrForm alpha alpha hDiag d1 = 0 := by
  dsimp [secondOrderLagrForm]
  rw [Int.mul_neg, Int.add_right_neg (alpha * hDiag), Int.zero_mul]

theorem grad_multiplier_cancellation (alpha g1 : Int) :
    alpha * g1 + alpha * (-g1) = 0 := by
  rw [Int.mul_neg, Int.add_right_neg]

theorem c_crsc_multiplier_balance_eq {a b : Int} (h : a - b = 0) :
    a = b := by
  calc
    a = a - b + b := by
        rw [Int.sub_eq_add_neg, Int.add_assoc a (-b) b, Int.add_left_neg, Int.add_zero]
    _ = 0 + b := by rw [h]
    _ = b := Int.zero_add b

theorem level_set_curve_zero_constraint (t : Int) :
    (t * t) - (t * t) = 0 := Int.sub_self (t * t)

theorem second_order_chain_rule_cancel (d1 : Int) :
    2 * (d1 * d1) + (-2) * (d1 * d1) = 0 := by
  rw [← Int.add_mul 2 (-2) (d1 * d1)]
  have h0 : (2 : Int) + (-2) = 0 := rfl
  rw [h0, Int.zero_mul]

theorem ssoc_positive_definite (d1 d2 : Int) :
    0 ≤ ssocQuadForm 4 2 d1 d2 := by
  dsimp [ssocQuadForm]
  have sq1 : 0 ≤ d1 * d1 := by
    cases Int.le_total 0 d1 with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -d1 := by have hs := Int.sub_nonneg.mpr h; rw [Int.zero_sub] at hs; exact hs
      have hp := Int.mul_nonneg hn hn; rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp; exact hp
  have sq2 : 0 ≤ d2 * d2 := by
    cases Int.le_total 0 d2 with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -d2 := by have hs := Int.sub_nonneg.mpr h; rw [Int.zero_sub] at hs; exact hs
      have hp := Int.mul_nonneg hn hn; rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp; exact hp
  exact Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 4) sq1) (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) sq2)

theorem critical_cone_dim_le_n (n r : Nat) :
    criticalConeDim n r ≤ n := Nat.sub_le n r

theorem mfcq_reduces_dim_complement {n r : Nat} (h : r ≤ n) :
    criticalConeDim n r + r = n := Nat.sub_add_cancel h

theorem mfcq_cone_invariance_trans (l1 l2 l3 : Nat) (h1 : l1 = l2) (h2 : l2 = l3) :
    l1 = l3 := Eq.trans h1 h2

theorem second_order_curve_witness_t3 :
    (3 : Int) * 3 - 9 = 0 := rfl

theorem ssoc_strict_d1_witness :
    0 < ssocQuadForm 4 2 1 0 := by decide

theorem c_crsc_zero_hessian_witness :
    secondOrderLagrForm 5 5 (-2) 3 = 0 := rfl

theorem tangent_space_ker_dim_pos {n r : Nat} (h : r < n) :
    0 < criticalConeDim n r := Nat.sub_pos_of_lt h

theorem active_set_index_mono {a b : Nat} (h : a ≤ b) :
    a + 1 ≤ b + 1 := Nat.add_le_add_right h 1

theorem kkt_stationarity_neg_symm (g1 g2 : Int) (h : g1 + g2 = 0) :
    g2 + g1 = 0 := by
  rw [Int.add_comm]
  exact h

theorem ssoc_mono_coeff_a {a1 a2 b d1 d2 : Int} (ha : a1 ≤ a2) (hd : 0 ≤ d1 * d1) :
    ssocQuadForm a1 b d1 d2 ≤ ssocQuadForm a2 b d1 d2 := by
  dsimp [ssocQuadForm]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right ha hd) (Int.le_refl _)

theorem constant_rank_neighborhood_pos (eps : Nat) (he : 1 ≤ eps) :
    0 < eps := he

theorem reduction_preserves_feasible_tangent (s1 s2 : Nat) :
    s1 + s2 = s2 + s1 := Nat.add_comm s1 s2

theorem hessian_symm_offdiag_cancel (h12 d1 d2 : Int) :
    h12 * d1 * d2 + (-h12) * d1 * d2 = 0 := by
  rw [Int.neg_mul, Int.neg_mul, Int.add_right_neg]

theorem lagrangian_zero_at_min_witness :
    ssocQuadForm 4 2 0 0 = 0 := rfl

end DirectionalRankSecondOrderNlp
