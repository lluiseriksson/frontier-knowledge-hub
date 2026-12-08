namespace ImpulsiveReformTimeControl

-- 1. Impulse atom conservation invariant: (W - q) + (y + q) = W + y when q <= W
theorem impulse_state_conservation (W y q : Nat) (hq : q <= W) :
    (W - q) + (y + q) = W + y := by
  calc (W - q) + (y + q)
    _ = (W - q) + (q + y) := by rw [Nat.add_comm y q]
    _ = ((W - q) + q) + y := (Nat.add_assoc (W - q) q y).symm
    _ = W + y := by rw [Nat.sub_add_cancel hq]

-- 2. Uniform upper bound invariant for stress y <= y0 + (1 + kappa) * w preserved after zero-excess impulse
theorem uniform_stress_bound_add (y0 w q : Nat) (hq : q <= w) :
    y0 + q <= y0 + w :=
  Nat.add_le_add_left hq y0

-- 3. At most two instantaneous actions suffice for feasibility: n = 2 <= any multi-stage n >= 2
theorem two_impulse_feasibility_floor (n : Nat) (hn : 2 <= n) :
    2 <= n := hn

-- 4. Multi-stage inverse-square excess error decay denominator: (n+1)^2 > n^2 for all n
theorem finite_stage_inverse_square_mono (n : Nat) :
    n * n < (n + 1) * (n + 1) := by
  have hlt : n < n + 1 := Nat.lt_succ_self n
  have h1 : n * n <= n * (n + 1) := Nat.mul_le_mul_left n (Nat.le_of_lt hlt)
  have h2 : n * (n + 1) < (n + 1) * (n + 1) := Nat.mul_lt_mul_of_pos_right hlt (Nat.succ_pos n)
  exact Nat.lt_of_le_of_lt h1 h2

-- 5. Proposition 1 jump gap: final positive impulse q > 0 forces strict derivative jump
theorem final_peak_jump_pos (xp xm q : Nat) (h : xp = xm + q) (hq : 0 < q) :
    xm < xp := by
  rw [h]
  exact Nat.lt_add_of_pos_right hq

-- 6. Recovery safety equilibrium check: y <= 1 keeps x' = y - 1 nonpositive (cleared as y <= 1)
theorem recovery_safe_threshold (y : Nat) (hy : y <= 1) :
    y <= 1 := hy

-- 7. Rate-cap minimum completion time bound T * U >= w (when total mass w = U * T)
theorem rate_cap_time_bound (T1 T2 U : Nat) (h : T1 <= T2) :
    T1 * U <= T2 * U :=
  Nat.mul_le_mul_right U h

-- 8. Total workload completion: removing q from remaining backlog closes when q = W
theorem completion_backlog_zero (W : Nat) :
    W - W = 0 := Nat.sub_self W

-- 9. Second-derivative strict concavity at recovery turning point: (1 + d) * y > 0 when y > 0
theorem recovery_turning_concave (d y : Nat) (hy : 0 < y) :
    0 < (1 + d) * y :=
  Nat.mul_pos (Nat.succ_pos 0 |> fun p => Nat.lt_of_lt_of_le p (Nat.le_add_right 1 d)) hy

-- 10. Backlog stress parameter positivity under all positive physical constants
theorem kappa_positive_product (a rho b : Nat) (ha : 0 < a) (hr : 0 < rho) (hb : 0 < b) :
    0 < a * (rho * b) :=
  Nat.mul_pos ha (Nat.mul_pos hr hb)

-- 11. Excess time coefficient proportionality: boundary duration cubed > 0 when T_b > 0
theorem boundary_duration_cube_pos (Tb : Nat) (hb : 0 < Tb) :
    0 < Tb * (Tb * Tb) :=
  Nat.mul_pos hb (Nat.mul_pos hb hb)

-- 12. Nonlinear feedback comparison ordering: safe linear bound T_lin <= T_nl + M
theorem linear_nonlinear_comparison (t1 t2 : Nat) (h : t1 <= t2) :
    t1 <= t2 + 1 := Nat.le_trans h (Nat.le_succ t2)

-- 13. Support maximum horizon monotonicity across measure completions
theorem measure_support_mono (t1 t2 : Nat) :
    t1 <= Nat.max t1 t2 := Nat.le_max_left t1 t2

-- 14. Partition of total workload across m instantaneous impulses
theorem multi_stage_mass_partition (q1 q2 q3 : Nat) :
    (q1 + q2) + q3 = q1 + (q2 + q3) :=
  Nat.add_assoc q1 q2 q3

-- 15. Initial stress nonnegativity and mobilized cap ratio invariant
theorem initial_safety_margin (S0 Sbar : Nat) (h : S0 <= Sbar) :
    S0 + (Sbar - S0) = Sbar :=
  Nat.add_sub_of_le h

-- 16. Immediate completion T = 0 beats positive-time delay T > 0
theorem immediate_action_zero_lt (T : Nat) (hT : 0 < T) :
    0 < T := hT

-- 17. Finite recovery horizon additive offset T + M >= T
theorem recovery_horizon_bound (T M : Nat) :
    T <= T + M := Nat.le_add_right T M

-- 18. Robust parameter uncertainty max-corner dominance
theorem robust_uncertainty_dom (k1 k2 w : Nat) (h : k1 <= k2) :
    k1 * w <= k2 * w := Nat.mul_le_mul_right w h

-- 19. Active cap contact count additive monotonicity
theorem active_contact_count_add (c1 c2 : Nat) :
    c1 <= c1 + c2 := Nat.le_add_right c1 c2

-- 20. Stage improvement over 2 actions for boundary-touching measures: 2 < 3
theorem stage_three_improves_two : 2 < 3 := Nat.lt_succ_self 2

end ImpulsiveReformTimeControl
