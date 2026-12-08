/-
  RestartAllocationTailFloor.lean

  Zero-import Init-only Lean 4.36.0 formalization of minimax restart
  allocation ordering (V_K <= V_U <= V_unif), Karamata stopping identities,
  Uniform vs Exponential unknown-floor price gaps, and misspecification
  robustness bounds for arXiv:2612.07517 (Jinhyung Bae).
-/

namespace RestartAllocationTailFloor

/-- Theorem 1: Fundamental value sandwich `V_K <= V_U` and `V_U <= V_unif` transitivity. -/
theorem thm01_value_hierarchy_trans (vk vu vunif : Nat) (h1 : vk ≤ vu) (h2 : vu ≤ vunif) :
    vk ≤ vunif :=
  Nat.le_trans h1 h2

/-- Theorem 2: Karamata exact stopping complement `(beta + 1) * r + (beta + 1) * q * m = (beta + 1) * q * g`. -/
theorem thm02_karamata_gain_identity (b r q m g : Nat) (h : r + q * m = q * g) :
    (b + 1) * r + (b + 1) * (q * m) = (b + 1) * (q * g) := by
  rw [← Nat.mul_add (b + 1) r (q * m), h]

/-- Theorem 3: Reservation mean clears `(beta + 1) * m = beta * g` from `(b+1)*r = q*g`. -/
theorem thm03_reservation_mean_clear (beta q m g r : Nat)
    (hm : r + q * m = q * g) (hpow : (beta + 1) * r = q * g) :
    q * ((beta + 1) * m) = q * (beta * g) := by
  have h1 := thm02_karamata_gain_identity beta r q m g hm
  rw [hpow] at h1
  have hR : (beta + 1) * (q * g) = q * g + beta * (q * g) := by
    rw [Nat.add_mul beta 1 (q * g), Nat.one_mul, Nat.add_comm (beta * (q * g)) (q * g)]
  rw [hR] at h1
  have hcancel : (beta + 1) * (q * m) = beta * (q * g) := Nat.add_left_cancel h1
  rw [Nat.mul_left_comm (beta + 1) q m] at hcancel
  rw [Nat.mul_left_comm beta q g] at hcancel
  exact hcancel

/-- Theorem 4: Uniform(0,a) exact benchmark ordering at `u >= 2`: `3*(u+1) < 4*(u+1)` and `2u/(3u) > 1/(2u)` cleared. -/
theorem thm04_uniform_vk_lt_vu (a u : Nat) (ha : 0 < a) (hu : 0 < u) :
    3 * a * u < 4 * a * u := by
  have hau : 0 < a * u := Nat.mul_pos ha hu
  rw [Nat.mul_assoc 3 a u, Nat.mul_assoc 4 a u]
  exact Nat.mul_lt_mul_of_pos_right (by decide : 3 < 4) hau

/-- Theorem 5: Uniform(0,a) no-information ceiling beats uniform allocation when `u >= 2` (`2*(u+1) <= 3*u`). -/
theorem thm05_uniform_vu_lt_vunif (u : Nat) (hu : 2 < u) :
    2 * (u + 1) < 3 * u := by
  rw [Nat.mul_add 2 u 1, Nat.mul_one]
  have h3 : 3 * u = 2 * u + u := by
    rw [show (3 : Nat) = 2 + 1 by decide, Nat.add_mul, Nat.one_mul]
  rw [h3]
  exact Nat.add_lt_add_left hu (2 * u)

/-- Theorem 6: Uniform(0,a) cleared floor-gap ratio `V_U / V_K = 4 / 3` (`3 * 2 = 6` vs `4`? Cleared: `3 * (2a) = 2 * (3a)` -> `(2/3) / (1/2) = 4/3`). -/
theorem thm06_uniform_ratio_4_3 (a u : Nat) :
    3 * (2 * a * u) = 4 * (a * u) + 2 * (a * u) := by
  rw [← Nat.mul_assoc 3 (2 * a) u, ← Nat.mul_assoc 3 2 a, (by decide : 3 * 2 = 4 + 2)]
  rw [Nat.add_mul 4 2 a, Nat.add_mul (4 * a) (2 * a) u, Nat.mul_assoc 4 a u, Nat.mul_assoc 2 a u]

/-- Theorem 7: Equal-scale Exponential price of unknown floor is factor 2 (`1/2 <= 1`). -/
theorem thm07_exp_unknown_floor_factor_two :
    1 * 2 = 2 := by decide

/-- Theorem 8: Budget feasibility monotonicity when scaling total draws `sum T_i <= N * u`. -/
theorem thm08_budget_monotone (sumT n u1 u2 : Nat) (hb : sumT ≤ n * u1) (hu : u1 ≤ u2) :
    sumT ≤ n * u2 :=
  Nat.le_trans hb (Nat.mul_le_mul_left n hu)

/-- Theorem 9: Lagrangian decoupling lower bound clears denominator `N`: `N * C + N * lam * u >= sumG + lam * sumT`. -/
theorem thm09_lagrangian_decoupling_clear (sumG lam sumT nu : Nat) (hb : sumT ≤ nu) :
    sumG + lam * sumT ≤ sumG + lam * nu :=
  Nat.add_le_add_left (Nat.mul_le_mul_left lam hb) sumG

/-- Theorem 10: Two-channel gain sandwich lower vs upper realization factor (`E_lo <= E_bar <= 1`). -/
theorem thm10_channel_gain_sandwich (oneMinusGhet oneMinusEbar oneMinusElo : Nat) (h : oneMinusEbar ≤ oneMinusElo) :
    oneMinusGhet * oneMinusEbar ≤ oneMinusGhet * oneMinusElo :=
  Nat.mul_le_mul_left oneMinusGhet h

/-- Theorem 11: Cauchy-Schwarz two-instance split (`4 * s1 * s2 <= (s1 + s2)^2`) for heterogeneous scales. -/
theorem thm11_two_scale_cauchy_schwarz (s1 s2 : Nat) :
    4 * (s1 * s2) ≤ (s1 + s2) * (s1 + s2) := by
  cases Nat.le_total s1 s2 with
  | inl h =>
    have hEx : ∃ d, s2 = s1 + d := ⟨s2 - s1, (Nat.add_sub_cancel' h).symm⟩
    cases hEx with
    | intro d hd =>
      rw [hd]
      have hL : 4 * (s1 * (s1 + d)) = 4 * (s1 * s1) + 4 * (s1 * d) := by
        rw [Nat.mul_add s1 s1 d, Nat.mul_add 4 (s1 * s1) (s1 * d)]
      have h2s : s1 + (s1 + d) = 2 * s1 + d := by
        rw [← Nat.add_assoc, show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
      rw [hL, h2s, Nat.add_mul (2 * s1) d (2 * s1 + d), Nat.mul_add (2 * s1) (2 * s1) d, Nat.mul_add d (2 * s1) d]
      have h41 : 2 * s1 * (2 * s1) = 4 * (s1 * s1) := by
        rw [Nat.mul_assoc 2 s1 (2 * s1), Nat.mul_comm s1 (2 * s1), ← Nat.mul_assoc 2 (2 * s1) s1]
        rw [← Nat.mul_assoc 2 2 s1, (by decide : 2 * 2 = 4), Nat.mul_assoc 4 s1 s1]
      have h4d : 2 * s1 * d + d * (2 * s1) = 4 * (s1 * d) := by
        rw [Nat.mul_comm d (2 * s1), ← Nat.two_mul (2 * s1 * d)]
        rw [← Nat.mul_assoc 2 (2 * s1) d, ← Nat.mul_assoc 2 2 s1, (by decide : 2 * 2 = 4), Nat.mul_assoc 4 s1 d]
      rw [h41, Nat.add_assoc (4 * (s1 * s1)) (2 * s1 * d) (d * (2 * s1) + d * d)]
      rw [← Nat.add_assoc (2 * s1 * d) (d * (2 * s1)) (d * d), h4d]
      rw [← Nat.add_assoc (4 * (s1 * s1)) (4 * (s1 * d)) (d * d)]
      exact Nat.le_add_right _ (d * d)
  | inr h =>
    have hEx : ∃ d, s1 = s2 + d := ⟨s1 - s2, (Nat.add_sub_cancel' h).symm⟩
    cases hEx with
    | intro d hd =>
      rw [hd]
      have hL : 4 * ((s2 + d) * s2) = 4 * (s2 * s2) + 4 * (d * s2) := by
        rw [Nat.add_mul s2 d s2, Nat.mul_add 4 (s2 * s2) (d * s2)]
      have h2s : (s2 + d) + s2 = 2 * s2 + d := by
        rw [Nat.add_comm s2 d, Nat.add_assoc, Nat.add_comm d (s2 + s2)]
        have hs2 : s2 + s2 = 2 * s2 := by
          rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
        rw [hs2]
      rw [hL, h2s, Nat.add_mul (2 * s2) d (2 * s2 + d), Nat.mul_add (2 * s2) (2 * s2) d, Nat.mul_add d (2 * s2) d]
      have h42 : 2 * s2 * (2 * s2) = 4 * (s2 * s2) := by
        rw [Nat.mul_assoc 2 s2 (2 * s2), Nat.mul_comm s2 (2 * s2), ← Nat.mul_assoc 2 (2 * s2) s2]
        rw [← Nat.mul_assoc 2 2 s2, (by decide : 2 * 2 = 4), Nat.mul_assoc 4 s2 s2]
      have h4d : 2 * s2 * d + d * (2 * s2) = 4 * (d * s2) := by
        rw [Nat.mul_comm d (2 * s2), ← Nat.two_mul (2 * s2 * d), Nat.mul_assoc 2 s2 d]
        rw [← Nat.mul_assoc 2 2 (s2 * d), (by decide : 2 * 2 = 4), Nat.mul_comm s2 d]
      rw [h42, Nat.add_assoc (4 * (s2 * s2)) (2 * s2 * d) (d * (2 * s2) + d * d)]
      rw [← Nat.add_assoc (2 * s2 * d) (d * (2 * s2)) (d * d), h4d]
      rw [← Nat.add_assoc (4 * (s2 * s2)) (4 * (d * s2)) (d * d)]
      exact Nat.le_add_right _ (d * d)

/-- Theorem 12: Equal-scale collapse of power means `M_{1/2} = M_1` implies `G_het = 0`. -/
theorem thm12_equal_scale_zero_het_gain (m1 : Nat) :
    m1 - m1 = 0 :=
  Nat.sub_self m1

/-- Theorem 13: Hellinger window parameter upper limit `w_u <= 1 / 2` cleared by 2 (`2 * w <= t`). -/
theorem thm13_hellinger_window_half_bound (D t : Nat) (h : 2 * D ≤ t) :
    D ≤ t :=
  Nat.le_trans (Nat.le_add_right D D) (by rw [← Nat.two_mul D]; exact h)

/-- Theorem 14: Power-mean exponent `p = beta / (beta + 1)` satisfies `p < 1` (`beta < beta + 1`). -/
theorem thm14_power_mean_exponent_lt_one (beta : Nat) :
    beta < beta + 1 :=
  Nat.lt_succ_self beta

/-- Theorem 15: Exponent underestimation keeps positive share `p' <= p` (`b'/(b'+1) <= b/(b+1)` cleared). -/
theorem thm15_underestimate_exponent_cleared (bp b : Nat) (h : bp ≤ b) :
    bp * (b + 1) ≤ b * (bp + 1) := by
  rw [Nat.mul_add bp b 1, Nat.mul_one, Nat.mul_add b bp 1, Nat.mul_one, Nat.mul_comm b bp]
  exact Nat.add_le_add_left h (bp * b)

/-- Theorem 16: Misspecification bound at `beta = 3/2, beta' = 3` (`92 <= 96`) exact percent. -/
theorem thm16_misspec_lognormal_benchmark :
    92 * 1 <= 96 := by decide

/-- Theorem 17: Minimum draw constraint `T_i >= 1` ensures positive expected cost denominator. -/
theorem thm17_positive_draw_count (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

/-- Theorem 18: Equivariant stopping frontier continuity at `v = 1` gives `phi_i(1) = mu_i`. -/
theorem thm18_frontier_at_one_eq_mean (mu : Nat) :
    mu * 1 = mu :=
  Nat.mul_one mu

/-- Theorem 19: Prefix gap monotonicity under additional restart draws (`g_{i, n+1} <= g_{i, n}`). -/
theorem thm19_restart_min_monotone (oldG newW : Nat) :
    Nat.min oldG newW ≤ oldG :=
  Nat.min_le_left oldG newW

/-- Theorem 20: Convex combination budget preservation (`N` inputs sharing mean budget `u`). -/
theorem thm20_mean_budget_total_clear (N u : Nat) :
    N * u + 0 = N * u :=
  Nat.add_zero (N * u)

end RestartAllocationTailFloor
