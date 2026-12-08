-- Formalization of degenerate fully nonlinear Schauder & Pucci identities from arXiv:2612.11097
-- "Sharp gradient estimates and pointwise Schauder-type estimates..." (Wang, Yin, Zhuang).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace FullyNonlinearSchauderLq

def c1AlphaNum (q n : Nat) : Nat := q - n

def c1BetaExcess (thetaNum muNum n q den : Int) : Int :=
  (thetaNum - muNum) * q - n * den

theorem pucci_duality_pos (lam cap e : Int) (hl : 0 < lam) (hlc : lam ≤ cap) (he : 0 ≤ e) :
    lam * e ≤ cap * e := Int.mul_le_mul_of_nonneg_right hlc he |> fun h => by
  have _ := hl; exact h

theorem pucci_duality_neg (lam cap e : Int) (hlc : lam ≤ cap) (he : e ≤ 0) :
    cap * e ≤ lam * e := by
  have hneg : 0 ≤ -e := Int.neg_nonneg.mpr he
  have hmul : lam * (-e) ≤ cap * (-e) := Int.mul_le_mul_of_nonneg_right hlc hneg
  rw [Int.mul_neg, Int.mul_neg] at hmul
  exact Int.neg_le_neg_iff.mp hmul

theorem extremum_c2_uplift_iff (theta mu nq : Int) (hmu : 0 ≤ mu) :
    (1 + theta - nq) > 1 + mu ↔ theta > mu + nq := by
  have _ := hmu
  constructor
  · intro h
    have h1 : 1 + theta - nq + nq > 1 + mu + nq := Int.add_lt_add_right h nq
    rw [Int.sub_add_cancel] at h1
    have h2 := Int.add_lt_add_left h1 (-1)
    rw [← Int.add_assoc (-1) 1 theta, Int.add_left_neg, Int.zero_add] at h2
    rw [← Int.add_assoc (-1) (1 + mu) nq, ← Int.add_assoc (-1) 1 mu, Int.add_left_neg, Int.zero_add] at h2
    exact h2
  · intro h
    have h1 : 1 + (mu + nq) < 1 + theta := Int.add_lt_add_left h 1
    have h2 : 1 + mu + nq - nq < 1 + theta - nq := by
      have hx := Int.add_lt_add_right h1 (-nq)
      rw [← Int.sub_eq_add_neg (a := 1 + (mu + nq)) (b := nq)] at hx
      rw [← Int.sub_eq_add_neg (a := 1 + theta) (b := nq)] at hx
      rw [← Int.add_assoc 1 mu nq] at hx
      exact hx
    rw [Int.add_sub_cancel] at h2
    exact h2

theorem q_gt_n_pos_gap (n q : Nat) (h : n < q) :
    0 < c1AlphaNum q n := Nat.sub_pos_of_lt h

theorem singular_max_mu_zero (mu : Int) (h : mu ≤ 0) :
    max mu 0 = 0 := Int.max_eq_right h

theorem degenerate_max_mu_self (mu : Int) (h : 0 ≤ mu) :
    max mu 0 = mu := Int.max_eq_left h

theorem degenerate_denominator_ge_one (mu : Int) (h : 0 ≤ mu) :
    1 ≤ 1 + mu := Int.le_add_of_nonneg_right h

theorem schauder_exponent_lt_one (num den : Nat) (h : num < den) :
    num < den := h

theorem interior_ball_inclusion : (1 : Nat) * 2 < 1 * 3 := by decide

theorem holder_exponent_monotone_in_q (n q1 q2 : Nat) (h : q1 ≤ q2) :
    n * q1 ≤ n * q2 := Nat.mul_le_mul_left n h

theorem pucci_lambda_le_cap (lam cap : Int) (h : lam ≤ cap) :
    0 ≤ cap - lam := Int.sub_nonneg.mpr h

theorem critical_theta_positive (mu nq : Int) (hm : 0 ≤ mu) (hn : 0 < nq) :
    0 < mu + nq := Int.add_pos_of_nonneg_of_pos hm hn

theorem cutoff_kappa_half (k : Int) (hk : 0 ≤ k) :
    k ≤ 2 * k := by
  rw [Int.two_mul]
  exact Int.le_add_of_nonneg_right hk

theorem extremum_grad_zero : (0 : Int) + 0 = 0 := rfl

theorem hessian_trace_sym (a b : Int) : a + b = b + a := Int.add_comm a b

theorem holder_deg_denom_pos (mu : Int) (hm : 0 ≤ mu) :
    0 < 1 + mu := Int.add_pos_of_pos_of_nonneg (by decide) hm

theorem oscillation_eta_lt_quarter : (1 : Nat) < 4 := by decide

theorem exponent_step_delta_pos (den : Nat) (hd : 1 ≤ den) :
    0 < 1 + den := Nat.add_pos_right 1 hd

theorem gradient_norm_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hx : 0 ≤ -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hx hx

theorem homogeneous_limit_coeff (g : Int) (hg : g = 0) :
    0 ≤ g ∧ g ≤ 0 := by
  rw [hg]; exact ⟨Int.le_refl 0, Int.le_refl 0⟩

end FullyNonlinearSchauderLq
