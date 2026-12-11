namespace KolmogorovNsGuidedDiffusion

theorem kolmogorov_reynolds_square (re : Nat) (h : re = 400) :
    re = 20 * 20 := by
  subst h; decide

theorem ddpm_alpha_bar_step (ab_prev an ab_n : Nat) (h : ab_n = ab_prev * an) :
    ab_n = ab_prev * an :=
  h

theorem ddpm_posterior_variance_shrinks (ab_prev ab_n den beta_tilde beta_n : Nat)
    (h1 : ab_n <= ab_prev) (_h2 : ab_prev <= den)
    (ht : beta_tilde * (den - ab_n) = (den - ab_prev) * beta_n) :
    beta_tilde * (den - ab_n) <= beta_n * (den - ab_n) := by
  rw [ht, Nat.mul_comm (den - ab_prev) beta_n]
  exact Nat.mul_le_mul_left beta_n (Nat.sub_le_sub_left h1 den)

theorem ddpm_weight_conservation (a_b b_n den : Nat) (h : a_b + b_n = den) :
    a_b <= den ∧ b_n <= den :=
  ⟨by subst h; exact Nat.le_add_right a_b b_n, by subst h; exact Nat.le_add_left b_n a_b⟩

theorem da_cost_half_nonneg (s1 s2 : Nat) :
    0 <= s1 * s1 + s2 * s2 :=
  Nat.zero_le _

theorem reynolds_diffusion_inv_pos (re : Nat) (h : re = 400) :
    0 < re := by
  subst h; decide

theorem conditional_score_decomposition (s_post s_prior s_lik : Nat)
    (h : s_post = s_prior + s_lik) :
    s_post - s_prior = s_lik := by
  subst h; exact Nat.add_sub_cancel_left s_prior s_lik

theorem sensor_nullspace_orthogonality (dot_prod : Int) (h : dot_prod = 0) :
    dot_prod * dot_prod = 0 := by
  subst h; decide

theorem ensemble_nonuniqueness_multiplicity (n_sol : Nat) (h : 2 <= n_sol) :
    1 < n_sol :=
  h

theorem observation_noise_variance_pos {gamma : Nat} (hg : 0 < gamma) :
    0 < gamma * gamma :=
  Nat.mul_pos hg hg

theorem reverse_step_noise_scale_nonneg (sig : Nat) :
    0 <= sig :=
  Nat.zero_le sig

theorem adjoint_time_reversal (t t_tot tau : Nat) (h : t + tau = t_tot) :
    tau = t_tot - t := by
  subst h; exact (Nat.add_sub_cancel_left t tau).symm

theorem kolmogorov_forcing_wavenumber (kf : Nat) (hk : 1 <= kf) :
    0 < kf :=
  hk

theorem vorticity_transport_nonneg (w_sq : Nat) :
    0 <= w_sq :=
  Nat.zero_le w_sq

theorem sparse_sensor_underdetermined (n_obs n_state : Nat) (h : n_obs < n_state) :
    0 < n_state - n_obs :=
  Nat.sub_pos_of_lt h

theorem instability_mode_rank_bound (r_obs n_dim : Nat) (h : r_obs <= n_dim) :
    r_obs <= n_dim :=
  h

theorem ddpm_forward_decay_product (a b c : Nat) :
    (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem residual_square_sum_comm (r1 r2 : Nat) :
    r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem posterior_mean_linearity (w0 wn x0 xn : Int) :
    w0 * x0 + wn * xn = wn * xn + w0 * x0 :=
  Int.add_comm (w0 * x0) (wn * xn)

theorem unobservable_energy_lower_bound (e_tot e_obs : Nat) (h : e_obs <= e_tot) :
    e_obs + (e_tot - e_obs) = e_tot :=
  Nat.add_sub_of_le h

end KolmogorovNsGuidedDiffusion
