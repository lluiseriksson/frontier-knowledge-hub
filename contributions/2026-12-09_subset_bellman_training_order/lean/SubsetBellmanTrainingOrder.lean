-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace SubsetBellmanTrainingOrder

def orderRegret (lPi lStar : Int) : Int := lPi - lStar

theorem regret_nonneg_of_optimal (lPi lStar : Int) (h : lStar <= lPi) :
    0 <= orderRegret lPi lStar := Int.sub_nonneg.mpr h

theorem regret_zero_for_optimal (lStar : Int) :
    orderRegret lStar lStar = 0 := Int.sub_self lStar

def bellmanMargin (lChild lParent : Int) : Int := lChild - lParent

theorem subset_bellman_soundness_step (l0 l1 l2 : Int)
    (h01 : l0 <= l1) (h12 : l1 <= l2) :
    l0 <= l2 := Int.le_trans h01 h12

theorem subset_bellman_telescoping (l0 l1 l2 : Int) :
    bellmanMargin l1 l0 + bellmanMargin l2 l1 = bellmanMargin l2 l0 := by
  unfold bellmanMargin
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg,
    Int.add_comm l1 (-l0), Int.add_assoc (-l0) l1 (l2 + -l1),
    Int.add_comm l2 (-l1), ← Int.add_assoc l1 (-l1) l2,
    Int.add_right_neg l1, Int.zero_add, Int.add_comm (-l0) l2]

theorem perturbed_affine_step_linear (q eps h b x : Int) :
    (q + eps * h) * x + b = q * x + (eps * h * x + b) := by
  rw [Int.add_mul, Int.add_assoc]

theorem zero_perturbation_reduces_to_q (q h b x : Int) :
    (q + 0 * h) * x + b = q * x + b := by
  rw [Int.zero_mul, Int.add_zero]

def additiveFirstOrderGap (lSub lAdd : Int) : Int := lSub - lAdd

theorem additive_gap_nonneg (lSub lAdd : Int) (h : lAdd <= lSub) :
    0 <= additiveFirstOrderGap lSub lAdd := Int.sub_nonneg.mpr h

theorem quad_loss_nonneg_diag (q1 q2 x1 x2 c : Int) (hq1 : 0 <= q1) (hq2 : 0 <= q2) (hc : 0 <= c) :
    0 <= q1 * (x1 * x1) + q2 * (x2 * x2) + c := by
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hq1 (sq_nonneg x1)) (Int.mul_nonneg hq2 (sq_nonneg x2))) hc

def boxDiameter (xUpper xLower : Int) : Int := xUpper - xLower

theorem box_containment_nonneg (xUpper xLower : Int) (h : xLower <= xUpper) :
    0 <= boxDiameter xUpper xLower := Int.sub_nonneg.mpr h

theorem box_diameter_singleton (x : Int) :
    boxDiameter x x = 0 := Int.sub_self x

theorem box_contraction_scaling (q xUpper xLower : Int) (hq : 0 <= q) (h : xLower <= xUpper) :
    0 <= q * boxDiameter xUpper xLower :=
  Int.mul_nonneg hq (box_containment_nonneg xUpper xLower h)

theorem commutative_shift_zero_regret (x b1 b2 : Int) :
    ((x + b1) + b2) - ((x + b2) + b1) = 0 := by
  rw [Int.add_assoc x b1 b2, Int.add_comm b1 b2, ← Int.add_assoc x b2 b1, Int.sub_self]

theorem bellman_potential_shift_invariant (cV cW beta c : Int) :
    (cV + c) - (cW + c) + beta = cV - cW + beta := by
  have hc : (cV + c) - (cW + c) = cV - cW := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
      Int.add_assoc cV c (-cW + -c), Int.add_left_comm c (-cW) (-c),
      Int.add_right_neg c, Int.add_zero]
  rw [hc]

theorem regret_monotone_in_pi (l1 l2 lStar : Int) (h : l1 <= l2) :
    orderRegret l1 lStar <= orderRegret l2 lStar := by
  unfold orderRegret
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-lStar)

theorem regret_antitone_in_star (lPi s1 s2 : Int) (h : s1 <= s2) :
    orderRegret lPi s2 <= orderRegret lPi s1 := by
  unfold orderRegret
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) lPi

theorem lp_dual_slack_nonneg (c0 phi c1 beta : Int) (h : c0 - c1 <= phi - beta) :
    0 <= (phi - beta) - (c0 - c1) := Int.sub_nonneg.mpr h

theorem terminal_box_margin_nonneg (lLo psi betaT cW : Int) (h : cW <= lLo + psi - betaT) :
    0 <= (lLo + psi - betaT) - cW := Int.sub_nonneg.mpr h

theorem subset_lattice_complement_sum (n k : Int) :
    k + (n - k) = n := by
  rw [Int.add_comm k (n - k), Int.sub_add_cancel]

theorem n4_d2_halving_power :
    (2 : Int) * 2 * 2 = 8 := by
  decide

theorem concrete_subset_bellman_check :
    orderRegret 15 11 = 4 ∧ boxDiameter 9 3 = 6 := by
  decide

end SubsetBellmanTrainingOrder
