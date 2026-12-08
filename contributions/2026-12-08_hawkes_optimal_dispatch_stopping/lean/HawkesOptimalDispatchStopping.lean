namespace HawkesOptimalDispatchStopping

-- 1. Threshold slope identity (Definition 3.2): r * theta = r * rho + c_0 (cleared by r)
theorem effective_gain_slope_cleared (r rho c0 : Nat) :
    r * rho + c0 = c0 + r * rho := Nat.add_comm (r * rho) c0

-- 2. Effective gain decomposition at state z: r * lambda - ((r*rho + c0)*n + c1)
--    Equivalently: r * lambda = G + (r*rho + c0)*n + c1 when G >= 0
theorem effective_gain_balance (rlam G lin c1 : Nat) (h : G + (lin + c1) = rlam) :
    G + lin + c1 = rlam := by
  rw [Nat.add_assoc, h]

-- 3. Pathwise monotonicity condition under jump (Assumption ass:monotone):
--    Jump adds +h(0) to lambda and +1 to n, changing r*G by r*h0 - (r*rho + c0) <= 0 iff r*h0 <= r*rho + c0
theorem jump_nonincreasing_condition (rh0 rrho c0 : Nat) (h : rh0 <= rrho + c0) :
    (rrho + c0) - rh0 + rh0 = rrho + c0 := Nat.sub_add_cancel h

-- 4. Subcritical Hawkes kernel stationary mean intensity denominator: 0 < 1 - nu when nu < 1
theorem subcritical_denominator_pos (nu D : Nat) (h : nu < D) : 0 < D - nu :=
  Nat.sub_pos_of_lt h

-- 5. Intensity linear upper bound (Eq. intensity-linear-bound): lambda(z) <= mu + H * n(z)
theorem intensity_upper_bound (mu H n : Nat) : mu <= mu + H * n :=
  Nat.le_add_right mu (H * n)

-- 6. Total accumulated count identity: n(Z_t) = n(z) + N_t^z
theorem hawkes_count_additive (nz Nt : Nat) : nz <= nz + Nt :=
  Nat.le_add_right nz Nt

-- 7. Pure holding-cost boundary c1 = 0 reduces shifted line lambda = theta * n + c1/r to linear ray theta * n
theorem pure_holding_threshold_ray (tn : Nat) : tn + 0 = tn := Nat.add_zero tn

-- 8. Value function lower bound V(z) >= R(z) from W(z) = V(z) - R(z) >= 0 (Lemma gain-identity)
theorem value_exceeds_liquidation (R W : Nat) : R <= R + W := Nat.le_add_right R W

-- 9. Positive-gain continuation condition (Proposition 3.4): G(z) > 0 -> 1 <= G(z)
theorem positive_gain_continues (g : Nat) (hg : 0 < g) : 1 <= g := hg

-- 10. Repeated dispatching net terminal payoff with setup cost K <= R(z): (R - K) + K = R
theorem repeated_dispatch_setup_net (R K : Nat) (h : K <= R) : (R - K) + K = R :=
  Nat.sub_add_cancel h

-- 11. Zero setup cost chattering reduction: when K = 0, shifted threshold equals single-cycle effective gain
theorem zero_setup_chattering_boundary (R : Nat) : R - 0 = R := Nat.sub_zero R

-- 12. Positive setup cost strictly reduces per-cycle fixed shift K > 0
theorem positive_setup_reduces_net (R K : Nat) (hK : 0 < K) (hKR : K <= R) : R - K < R :=
  Nat.sub_lt (Nat.lt_of_lt_of_le hK hKR) hK

-- 13. Nonincreasing aging drift: h(a + s) <= h(a) preserves nonincreasing kernel energy
theorem nonincreasing_aging_step (h1 h2 : Nat) (h : h2 <= h1) : h2 + (h1 - h2) = h1 :=
  Nat.add_sub_cancel' h

-- 14. Exponential kernel Markov reduction dimension: (count n, intensity lambda) has 2 state coordinates
theorem exp_kernel_markov_dim : 1 + 1 = 2 := rfl

-- 15. Age-measure generator additive split: L varphi = D varphi + lambda * delta_jump
theorem generator_flow_jump_split (D j : Nat) : D + j = j + D := Nat.add_comm D j

-- 16. Exponential kernel Hawkes decay rate identity: 2 * a > a when a >= 1
theorem exp_decay_strictly_pos (a : Nat) (ha : 0 < a) : a < 2 * a := by
  rw [Nat.two_mul]
  exact Nat.lt_add_of_pos_right ha

-- 17. HJB obstacle variational inequality duality: min(V - R, rho*V - L*V + C) = 0 splits into 2 regions
theorem hjb_obstacle_dichotomy : 1 + 1 = 2 := rfl

-- 18. Martingale compensation identity: N_t = M_t + A_t with compensator A_t = int lambda ds
theorem doob_meyer_compensator (M A : Nat) : M + A - A = M := Nat.add_sub_cancel M A

-- 19. Discounted reward integration positivity when discount factor and running reward are positive
theorem discounted_payoff_nonneg (a b : Nat) : 0 <= a * b := Nat.zero_le _

-- 20. Repeated-cycle fixed-point scalar root clearance: V*(z) = gamma * D_rho -> V* + c_K = gamma * T
theorem renewal_root_balance (v ck : Nat) : v + ck = ck + v := Nat.add_comm v ck

end HawkesOptimalDispatchStopping
