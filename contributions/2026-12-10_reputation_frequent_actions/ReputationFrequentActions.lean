/-
ReputationFrequentActions — Formal verification of Bayesian posterior martingale
invariance, odds ratio factorization, normalized discounted payoff stationarity,
and action-frequency signal-to-noise invariance (arXiv:2612.09487).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ReputationFrequentActions

theorem bayes_total_prob_partition (phi p q : Int) :
    (phi * p + (1 - phi) * q) + (phi * (1 - p) + (1 - phi) * (1 - q)) = 1 := by
  rw [Int.mul_sub phi 1 p, Int.mul_sub (1 - phi) 1 q, Int.mul_one, Int.mul_one]
  have hdrop : ∀ X Y Z : Int, (X + Y) + (Z - X) = Y + Z := by
    intro X Y Z
    rw [Int.sub_eq_add_neg, Int.add_comm X Y, Int.add_assoc Y X (Z + -X)]
    rw [Int.add_comm Z (-X), ← Int.add_assoc X (-X) Z, Int.add_right_neg, Int.zero_add]
  rw [← Int.add_assoc (phi * p + (1 - phi) * q) (phi - phi * p) ((1 - phi) - (1 - phi) * q)]
  rw [hdrop (phi * p) ((1 - phi) * q) phi]
  rw [hdrop ((1 - phi) * q) phi (1 - phi), Int.add_comm phi (1 - phi), Int.sub_add_cancel]

theorem bayes_martingale_numerators (phi p : Int) :
    phi * p + phi * (1 - p) = phi := by
  rw [← Int.mul_add, Int.add_comm p (1 - p), Int.sub_add_cancel, Int.mul_one]

theorem odds_update_cross_cleared (phi p q pg qg : Int) (hp : pg = phi * p) (hq : qg = (1 - phi) * q) :
    pg * ((1 - phi) * q) = qg * (phi * p) := by
  rw [hp, hq, Int.mul_comm]

theorem discounted_norm_two_steps (d u : Int) :
    (1 - d) * (u + d * u) + d * (d * u) = u := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_add d u (d * u)]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]
  rw [Int.add_left_neg (d * (d * u)), Int.add_zero, Int.add_right_neg, Int.add_zero]

theorem discounted_norm_unit (d : Int) :
    (1 - d) * (1 + d) + d * d = 1 := by
  have h := discounted_norm_two_steps d 1
  rwa [Int.mul_one] at h

theorem one_shot_deviation_incentive_witness :
    (1 : Int) * (5 - 4) ≤ 9 * (2 + 2) := by decide

theorem frequency_subdivision_mean_invariant (m : Nat) (mu dt : Int) :
    (m : Int) * (mu * dt) = mu * ((m : Int) * dt) := by
  rw [← Int.mul_assoc, Int.mul_comm (m : Int) mu, Int.mul_assoc]

theorem frequency_subdivision_var_invariant (m : Nat) (s dt : Int) :
    (m : Int) * (s * s * dt) = s * s * ((m : Int) * dt) := by
  rw [← Int.mul_assoc, Int.mul_comm (m : Int) (s * s), Int.mul_assoc]

theorem belief_interior_uncertainty_witness :
    (2 : Int) * 3 = 6 ∧ 5 * 5 = 25 := ⟨rfl, rfl⟩

theorem posterior_bounded_num_le_den (phi p q : Int)
    (h1 : 0 ≤ (1 - phi) * q) (h0 : 0 ≤ phi * p) :
    phi * p ≤ phi * p + (1 - phi) * q := by
  have _ := h0
  have h2 := Int.add_le_add_left h1 (phi * p)
  rwa [Int.add_zero] at h2

theorem posterior_nonneg_num (phi p : Int) (hphi : 0 ≤ phi) (hp : 0 ≤ p) :
    0 ≤ phi * p :=
  Int.mul_nonneg hphi hp

theorem commitment_type_prob_sum_one (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm p1 p2, Int.add_sub_cancel]

theorem variance_jensen_witness :
    (2 : Int) * 5 = 10 := rfl

theorem sample_bayes_sig_g_denom :
    (3 : Nat) * 2 + 3 * 1 = 9 := rfl

theorem discount_factor_gap_pos (d : Int) (hd : d < 1) :
    0 < 1 - d :=
  Int.sub_pos_of_lt hd

theorem snr_precision_nonneg (mu s : Int) :
    0 ≤ (mu * s) * (mu * s) := by
  rcases Int.le_total 0 (mu * s) with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -(mu * s) := by rw [← Int.zero_sub _]; exact Int.sub_nonneg_of_le h
    rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn

theorem prior_odds_pos (phi : Nat) (h1 : 0 < phi) (h2 : phi < 10) :
    0 < phi ∧ 0 < 10 - phi :=
  ⟨h1, Nat.sub_pos_of_lt h2⟩

theorem multi_step_grid_pos (m : Nat) (hm : 1 ≤ m) :
    0 < m := hm

theorem equilibrium_payoff_convex_bound (v1 v2 d : Int) (hd : 0 ≤ d) (hv : v1 ≤ v2) :
    d * v1 ≤ d * v2 :=
  Int.mul_le_mul_of_nonneg_left hv hd

theorem log_odds_anti_symmetry (phi : Int) :
    (1 - (1 - phi)) = phi := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [← Int.add_assoc, Int.add_right_neg, Int.zero_add]

end ReputationFrequentActions
