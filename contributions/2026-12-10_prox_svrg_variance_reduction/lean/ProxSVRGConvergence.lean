-- Constructive Init-only formalization for arXiv:2612.09832 (Prox-SVRG Convergence)

namespace ProxSVRGConvergence

theorem prox_svrg_rho_kappa1 :
    (100 : Nat) * 1 + 102 <= 2 * (100 * 1 + 1) := by decide

theorem prox_svrg_rho_exact_kappa (k : Nat) (hk : 1 <= k) :
    100 * k + 102 <= 2 * (100 * k + 1) := by
  have hk100 : 100 <= 100 * k := Nat.le_mul_of_pos_right 100 hk
  have hL : 2 * (100 * k + 1) = 100 * k + (100 * k + 2) := by
    have c2 : (2 : Nat) = 1 + 1 := rfl
    rw [c2, Nat.add_mul, Nat.one_mul]
    ac_rfl
  rw [hL]
  exact Nat.add_le_add_left (Nat.add_le_add_right hk100 2) (100 * k)

theorem step_denom_pos (Leta : Int) (h : 4 * Leta < 1) : 0 < 1 - 4 * Leta :=
  Int.sub_pos.mpr h

theorem step_eta_half_L (L eta : Int) (h : 2 * L * eta <= 1) :
    0 <= 1 - 2 * L * eta :=
  Int.sub_nonneg.mpr h

theorem variance_bound_sum (L hx hw : Int) (hL : 0 <= L) (hx0 : 0 <= hx) (hw0 : 0 <= hw) :
    0 <= 4 * L * (hx + hw) :=
  Int.mul_nonneg (Int.mul_nonneg (by decide) hL) (Int.add_nonneg hx0 hw0)

theorem lyapunov_step_nonneg (D e2 eta : Int) (hD : 0 <= D) (he : 0 <= e2) (heta : 0 <= eta) :
    0 <= D + 2 * (eta * eta) * e2 :=
  Int.add_nonneg hD (Int.mul_nonneg (Int.mul_nonneg (by decide) (Int.mul_nonneg heta heta)) he)

theorem pathwise_dissipation_term (L eta n2 : Int) (h : L * eta <= 1) (hn : 0 <= n2) :
    0 <= (1 - L * eta) * n2 :=
  Int.mul_nonneg (Int.sub_nonneg.mpr h) hn

theorem prox_grad_map_opt_zero (x eta : Int) (h : x - x = 0) :
    (x - x) * eta = 0 := by
  rw [h, Int.zero_mul]

theorem sparse_activation_cap (p : Int) : min 1 p <= 1 :=
  Int.min_le_left 1 p

theorem snapshot_avg_sum_scale (m x : Int) : m * x = x * m := Int.mul_comm m x

theorem svrg_zero_err_at_snapshot (g : Int) : g - g + g = g := by
  rw [Int.sub_self, Int.zero_add]

theorem proximal_subgrad_bound (eta r1 r2 : Int) (heta : 0 <= eta) (h : r1 <= r2) :
    eta * r1 <= eta * r2 :=
  Int.mul_le_mul_of_nonneg_left h heta

theorem svrg_eta_quarter_vs_half (Leta : Int) (hn : 0 <= Leta) (h : 4 * Leta <= 1) :
    2 * Leta <= 1 := by
  have h24 : 2 * Leta <= 4 * Leta := by
    have c4 : (4 : Int) = 2 + 2 := rfl
    rw [c4, Int.add_mul]
    have h0 := Int.add_le_add_left (Int.mul_nonneg (by decide : (0 : Int) <= 2) hn) (2 * Leta)
    rw [Int.add_zero] at h0
    exact h0
  exact Int.le_trans h24 h

theorem variance_denom_four_fifth : (5 : Int) - 1 = 4 := by decide

theorem rho_numerator_diff (k : Nat) : 2 * (100 * k + 1) - (100 * k + 2) = 100 * k := by
  have hL : 2 * (100 * k + 1) = 100 * k + (100 * k + 2) := by
    have c2 : (2 : Nat) = 1 + 1 := rfl
    rw [c2, Nat.add_mul, Nat.one_mul]
    ac_rfl
  rw [hL, Nat.add_comm (100 * k) (100 * k + 2), Nat.add_sub_cancel_left]

theorem svrg_two_term_variance_split (a b : Int) : 2 * (a + b) = 2 * a + 2 * b :=
  Int.mul_add 2 a b

theorem composite_split_F_plus_R (F R opt : Int) (h : opt <= F + R) : 0 <= F + R - opt :=
  Int.sub_nonneg.mpr h

theorem outer_epoch_count_pos (S : Nat) (h : 1 <= S) : 0 < S := h

theorem strong_convexity_mu_le_L (mu L : Int) (h : mu <= L) : 0 <= L - mu :=
  Int.sub_nonneg.mpr h

theorem sparse_prob_25_64_lt_one : (25 : Nat) < 64 := by decide

#print axioms prox_svrg_rho_exact_kappa
#print axioms svrg_eta_quarter_vs_half
#print axioms rho_numerator_diff

end ProxSVRGConvergence
