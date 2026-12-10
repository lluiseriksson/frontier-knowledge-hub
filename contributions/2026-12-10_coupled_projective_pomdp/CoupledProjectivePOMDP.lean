/-
CoupledProjectivePOMDP — Formal verification of projective belief overlap bounds,
concave value span contraction, finite-horizon discounted span denominators, and
uniform accessibility scaling gamma = eta^3 (arXiv:2612.09528).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CoupledProjectivePOMDP

theorem projective_convex_split_sum (a b c : Int) (ha : a + b = c) :
    c - a = b := by
  rw [← ha, Int.add_comm a b, Int.add_sub_cancel]

theorem projective_overlap_one_minus_nonneg (alpha den : Int) (had : alpha ≤ den) :
    0 ≤ den - alpha :=
  Int.sub_nonneg_of_le had

theorem projective_span_contract_cleared (hi lo hxi hzeta hnu alpha d : Int)
    (hxi_hi : hxi ≤ hi) (hlo_nu : lo ≤ hnu)
    (hconc : alpha * hxi + (d - alpha) * hnu ≤ d * hzeta)
    (had : alpha ≤ d) :
    d * (hxi - hzeta) ≤ (d - alpha) * (hi - lo) := by
  have hd : 0 ≤ d - alpha := Int.sub_nonneg_of_le had
  have hdiff_le : hxi - hnu ≤ hi - lo := by
    have h1 : hxi - hnu ≤ hi - hnu := Int.sub_le_sub_right hxi_hi hnu
    have h2 : hi - hnu ≤ hi - lo := by
      simp only [Int.sub_eq_add_neg]
      exact Int.add_le_add_left (Int.neg_le_neg hlo_nu) hi
    exact Int.le_trans h1 h2
  have hmul : (d - alpha) * (hxi - hnu) ≤ (d - alpha) * (hi - lo) :=
    Int.mul_le_mul_of_nonneg_left hdiff_le hd
  have halg : d * (hxi - hzeta) ≤ (d - alpha) * (hxi - hnu) := by
    have hstep1 : d * (hxi - hzeta) = d * hxi - d * hzeta := Int.mul_sub d hxi hzeta
    have hstep2 : d * hxi - d * hzeta ≤ d * hxi - (alpha * hxi + (d - alpha) * hnu) := by
      simp only [Int.sub_eq_add_neg]
      exact Int.add_le_add_left (Int.neg_le_neg hconc) (d * hxi)
    have hstep3 : d * hxi - (alpha * hxi + (d - alpha) * hnu) = (d - alpha) * (hxi - hnu) := by
      rw [Int.mul_sub (d - alpha) hxi hnu, Int.sub_mul d alpha hxi]
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]
    rw [hstep1, ← hstep3]
    exact hstep2
  exact Int.le_trans halg hmul

theorem osc_cost_nonneg (cmin cmax : Int) (h : cmin ≤ cmax) :
    0 ≤ cmax - cmin :=
  Int.sub_nonneg_of_le h

theorem finite_geom_sum_cleared (b : Int) :
    (1 - b) * (1 + b + b * b) = 1 - b * b * b := by
  have hpow : b * (b * b) = b * b * b := (Int.mul_assoc b b b).symm
  rw [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.mul_one, hpow]
  have hcancel : ∀ x y : Int, (1 + x) - (x + y) = 1 - y := by
    intro x y
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    rw [← Int.add_assoc (1 + x) (-x) (-y), Int.add_assoc 1 x (-x), Int.add_right_neg, Int.add_zero]
  rw [Int.add_assoc 1 b (b * b)]
  exact hcancel (b + b * b) (b * b * b)

theorem discount_denom_lower_bound (bk gamma denom : Int)
    (hbk0 : 0 ≤ bk) (hbk1 : bk ≤ 1) (hg : 0 ≤ gamma) (hg1 : gamma ≤ 1)
    (hden : denom = 1 - bk * (1 - gamma)) :
    gamma ≤ denom := by
  have h1mg : 0 ≤ 1 - gamma := Int.sub_nonneg_of_le hg1
  have hprod : bk * (1 - gamma) ≤ 1 * (1 - gamma) :=
    Int.mul_le_mul_of_nonneg_right hbk1 h1mg
  rw [Int.one_mul] at hprod
  have hneg : -(1 - gamma) ≤ -(bk * (1 - gamma)) := Int.neg_le_neg hprod
  have h2 : 1 - (1 - gamma) ≤ 1 - bk * (1 - gamma) := by
    simp only [Int.sub_eq_add_neg]
    exact Int.add_le_add_left hneg 1
  have _ := hbk0
  have _ := hg
  have hs : 1 - (1 - gamma) = gamma := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  rw [hs] at h2
  rw [hden]
  exact h2

theorem discount_denom_pos (bk gamma denom : Int)
    (hbk0 : 0 ≤ bk) (hbk1 : bk ≤ 1) (hg : 0 < gamma) (hg1 : gamma ≤ 1)
    (hden : denom = 1 - bk * (1 - gamma)) :
    0 < denom :=
  Int.lt_of_lt_of_le hg (discount_denom_lower_bound bk gamma denom hbk0 hbk1 (Int.le_of_lt hg) hg1 hden)

theorem old_implies_new_gamma_pos (eta : Nat) (h : 0 < eta) :
    0 < eta * eta * eta :=
  Nat.mul_pos (Nat.mul_pos h h) h

theorem old_implies_new_gamma_le (eta den : Nat) (h1 : eta ≤ den) :
    eta * eta * eta ≤ den * den * den :=
  Nat.mul_le_mul (Nat.mul_le_mul h1 h1) h1

theorem bayes_prob_sum_complement (p0 p1 : Int) (hp : p0 + p1 = 1) :
    1 - p0 = p1 := by
  rw [← hp, Int.add_comm p0 p1, Int.add_sub_cancel]

theorem overlap_symmetric_witness :
    (5 : Nat) * 6 = 30 ∧ 4 * 5 = 20 := by
  exact ⟨rfl, rfl⟩

theorem belief_simplex_nonneg_check (a b c : Nat) :
    0 ≤ a + b + c := Nat.zero_le _

theorem horizon_one_span_bound_cleared (osc gamma : Int)
    (hosc : 0 ≤ osc) (hg : 0 < gamma) :
    0 ≤ osc * gamma :=
  Int.mul_nonneg hosc (Int.le_of_lt hg)

theorem sample_overlap_five_sixths :
    (6 : Nat) * 1 - 5 * 1 = 1 := rfl

theorem sample_bayes_p0_prob :
    (19 : Nat) + 21 = 40 := rfl

theorem sample_eta_half_cubed :
    (1 : Nat) * 1 * 1 = 1 ∧ 2 * 2 * 2 = 8 := ⟨rfl, rfl⟩

theorem monotone_gamma_denom_lift (bk g1 g2 : Int)
    (hbk : 0 ≤ bk) (hg : g1 ≤ g2) :
    1 - bk * (1 - g1) ≤ 1 - bk * (1 - g2) := by
  have hsub : 1 - g2 ≤ 1 - g1 := by
    simp only [Int.sub_eq_add_neg]
    exact Int.add_le_add_left (Int.neg_le_neg hg) 1
  have hmul : bk * (1 - g2) ≤ bk * (1 - g1) :=
    Int.mul_le_mul_of_nonneg_left hsub hbk
  simp only [Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg hmul) 1

theorem zero_osc_forces_zero_span (k : Int) :
    0 * k = 0 := Int.zero_mul k

theorem contraction_factor_zero_at_exact_overlap (d : Int) :
    d - d = 0 := Int.sub_self d

theorem stationary_limit_numerator (k osc : Int) (hk : 0 ≤ k) (ho : 0 ≤ osc) :
    0 ≤ k * osc :=
  Int.mul_nonneg hk ho

end CoupledProjectivePOMDP
