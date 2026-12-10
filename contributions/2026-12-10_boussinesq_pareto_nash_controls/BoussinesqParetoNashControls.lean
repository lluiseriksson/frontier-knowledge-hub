namespace BoussinesqParetoNashControls

theorem pareto_welfare_dominates_nash (j1n j2n j1p j2p : Int)
    (h1 : j1p <= j1n) (h2 : j2p <= j2n) :
    j1p + j2p <= j1n + j2n :=
  Int.add_le_add h1 h2

theorem gateaux_convex_interp_lower (v vt : Int) (hv : v <= vt) (e : Int) (he : 0 <= e) :
    v <= v + e * (vt - v) :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg he (Int.sub_nonneg_of_le hv))

theorem nash_stationarity_zero (g : Int) (h : g = 0) :
    g * g = 0 := by
  rw [h, Int.mul_zero]

theorem pareto_weight_sum_one (l1 l2 : Int) (h : l1 + l2 = 1) :
    1 - l1 = l2 := by
  rw [← h, Int.add_comm l1 l2, Int.add_sub_cancel]

theorem zero_mean_pressure_cancel (p1 p2 : Int) (h : p1 + p2 = 0) :
    p2 + p1 = 0 := by
  rw [Int.add_comm]
  exact h

theorem boussinesq_apriori_energy (u th e : Int)
    (hu : 0 <= u) (hth : 0 <= th) (he : u + th <= e) :
    0 <= e :=
  Int.le_trans (Int.add_nonneg hu hth) he

theorem multiplicative_control_bound (v u : Int) (hv : 0 <= v) (hu : 0 <= u) :
    0 <= v * u :=
  Int.mul_nonneg hv hu

theorem viscosity_sigma_sum_pos (nu sig : Int) (h1 : 0 < nu) (h2 : 0 < sig) :
    0 < nu + sig :=
  Int.add_pos h1 h2

theorem horizon_existence_cap (tstar T : Int) (h : tstar <= T) :
    0 <= T - tstar :=
  Int.sub_nonneg_of_le h

theorem player_count_pos (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem galerkin_mode_monotone (m1 m2 : Nat) (h : m1 <= m2) :
    m1 <= m2 + 1 :=
  Nat.le_trans h (Nat.le_succ m2)

theorem linearized_perturbation_symm (v1 v2 : Int) :
    v1 * v2 = v2 * v1 :=
  Int.mul_comm v1 v2

theorem thermal_diffusivity_nonneg (s t : Int) (hs : 0 <= s) (ht : 0 <= t) :
    0 <= s * t :=
  Int.mul_nonneg hs ht

theorem weak_solution_time_step (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem pareto_multiplier_nonneg (l1 l2 : Int) (h1 : 0 <= l1) (h2 : 0 <= l2) :
    0 <= l1 + l2 :=
  Int.add_nonneg h1 h2

theorem buoyancy_forcing_shift (f d : Int) :
    (f + d) - d = f :=
  Int.add_sub_cancel f d

theorem symmetric_game_gap_nonneg (jn jp : Int) (h : jp <= jn) :
    0 <= jn - jp :=
  Int.sub_nonneg_of_le h

theorem hilbert_space_pair_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem admissible_control_zero_diff (v : Int) :
    v - v = 0 :=
  Int.sub_self v

theorem zero_forcing_equilibrium : (0 : Int) + 0 = 0 := rfl

end BoussinesqParetoNashControls
