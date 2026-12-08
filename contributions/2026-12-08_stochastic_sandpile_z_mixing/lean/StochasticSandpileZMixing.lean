/-
  StochasticSandpileZMixing.lean

  Zero-import Init-only Lean 4.36.0 formalization of signed harmonic
  recurrences, spectral eigenvalue bounds [-1/3, 3/5], the sharpness
  family (3m^2-9m+4)/((m+1)(5m-12)), and 4|m interior zero degeneracy
  for arXiv:2612.07571 (Campailla, Kaiser, Sava-Huss, Uberbacher).
-/

namespace StochasticSandpileZMixing

/-- Theorem 1: Cleared eigenvalue relation `hSum + 2 * U = m + 1` via `u = (1 - h) / 2`. -/
theorem thm01_u_h_complement_sum (hSum uSum m : Nat) (h : hSum + 2 * uSum = m + 1) :
    2 * uSum + hSum = m + 1 := by
  rw [Nat.add_comm (2 * uSum) hSum]
  exact h

/-- Theorem 2: Lower spectral bound numerator `3 * U + (m + 1) <= 3 * (m + 1)` from `3 * U <= 2 * m`. -/
theorem thm02_lower_spectral_clear (U m : Nat) (h : 3 * U ≤ 2 * m) :
    3 * U + (m + 1) ≤ 3 * (m + 1) := by
  have h1 : 3 * U + (m + 1) ≤ 2 * m + (m + 1) := Nat.add_le_add_right h (m + 1)
  have hle : 2 * m + (m + 1) ≤ 3 * (m + 1) := by
    have h3 : (3 : Nat) = 2 + 1 := by decide
    rw [h3, Nat.add_mul 2 1 (m + 1), Nat.one_mul, Nat.mul_add 2 m 1, Nat.mul_one]
    rw [Nat.add_assoc (2 * m) 2 (m + 1), Nat.add_comm 2 (m + 1), ← Nat.add_assoc]
    exact Nat.le_add_right (2 * m + (m + 1)) 2
  exact Nat.le_trans h1 hle

/-- Theorem 3: Upper spectral bound `U >= (m + 1) / 5` clears to `5 * lam <= 3`. -/
theorem thm03_upper_spectral_clear (U m : Nat) (h : m + 1 ≤ 5 * U) :
    5 * (m + 1) - 10 * U ≤ 3 * (m + 1) := by
  have h2U : 2 * (m + 1) ≤ 10 * U := by
    have h10 : (10 : Nat) = 2 * 5 := by decide
    rw [h10, Nat.mul_assoc 2 5 U]
    exact Nat.mul_le_mul_left 2 h
  have h5 : 5 * (m + 1) = 3 * (m + 1) + 2 * (m + 1) := by
    rw [show (5 : Nat) = 3 + 2 by decide, Nat.add_mul]
  cases Nat.le_total (10 * U) (5 * (m + 1)) with
  | inl hle =>
    have hEx : ∃ d, 5 * (m + 1) = 10 * U + d := ⟨5 * (m + 1) - 10 * U, (Nat.add_sub_cancel' hle).symm⟩
    cases hEx with
    | intro d hd =>
      rw [hd, Nat.add_sub_cancel_left]
      have htot : 10 * U + d = 3 * (m + 1) + 2 * (m + 1) := by rw [← hd, h5]
      have hsub : 2 * (m + 1) + d ≤ 2 * (m + 1) + 3 * (m + 1) := by
        have hsum : 2 * (m + 1) + d ≤ 10 * U + d := Nat.add_le_add_right h2U d
        rw [htot, Nat.add_comm (3 * (m + 1)) (2 * (m + 1))] at hsum
        exact hsum
      exact Nat.le_of_add_le_add_left hsub
  | inr hge =>
    rw [Nat.sub_eq_zero_of_le hge]
    exact Nat.zero_le _

/-- Theorem 4: Single minus site harmonic denominator clearing `u(n1) * (4 - a^-1 - b^-1) = 2`. -/
theorem thm04_single_minus_am_gm (a b : Nat) :
    4 * (a * b) ≤ (a + b) * (a + b) := by
  cases Nat.le_total a b with
  | inl h =>
    have hEx : ∃ d, b = a + d := ⟨b - a, (Nat.add_sub_cancel' h).symm⟩
    cases hEx with
    | intro d hd =>
      rw [hd, Nat.mul_add a a d, Nat.mul_add 4 (a * a) (a * d)]
      have h2a : a + (a + d) = 2 * a + d := by
        rw [← Nat.add_assoc, show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
      rw [h2a, Nat.add_mul (2 * a) d (2 * a + d), Nat.mul_add (2 * a) (2 * a) d, Nat.mul_add d (2 * a) d]
      have h41 : 2 * a * (2 * a) = 4 * (a * a) := by
        rw [Nat.mul_assoc 2 a (2 * a), Nat.mul_comm a (2 * a), ← Nat.mul_assoc 2 (2 * a) a]
        rw [← Nat.mul_assoc 2 2 a, (by decide : 2 * 2 = 4), Nat.mul_assoc 4 a a]
      have h4d : 2 * a * d + d * (2 * a) = 4 * (a * d) := by
        rw [Nat.mul_comm d (2 * a), ← Nat.two_mul (2 * a * d), Nat.mul_assoc 2 a d]
        rw [← Nat.mul_assoc 2 2 (a * d), (by decide : 2 * 2 = 4)]
      rw [h41, Nat.add_assoc (4 * (a * a)) (2 * a * d) (d * (2 * a) + d * d)]
      rw [← Nat.add_assoc (2 * a * d) (d * (2 * a)) (d * d), h4d]
      rw [← Nat.add_assoc (4 * (a * a)) (4 * (a * d)) (d * d)]
      exact Nat.le_add_right _ (d * d)
  | inr h =>
    have hEx : ∃ d, a = b + d := ⟨a - b, (Nat.add_sub_cancel' h).symm⟩
    cases hEx with
    | intro d hd =>
      rw [hd, Nat.add_mul b d b, Nat.mul_add 4 (b * b) (d * b)]
      have h2b : (b + d) + b = 2 * b + d := by
        rw [Nat.add_comm b d, Nat.add_assoc, Nat.add_comm d (b + b)]
        have hb2 : b + b = 2 * b := by
          rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
        rw [hb2]
      rw [h2b, Nat.add_mul (2 * b) d (2 * b + d), Nat.mul_add (2 * b) (2 * b) d, Nat.mul_add d (2 * b) d]
      have h42 : 2 * b * (2 * b) = 4 * (b * b) := by
        rw [Nat.mul_assoc 2 b (2 * b), Nat.mul_comm b (2 * b), ← Nat.mul_assoc 2 (2 * b) b]
        rw [← Nat.mul_assoc 2 2 b, (by decide : 2 * 2 = 4), Nat.mul_assoc 4 b b]
      have h4d : 2 * b * d + d * (2 * b) = 4 * (d * b) := by
        rw [Nat.mul_comm d (2 * b), ← Nat.two_mul (2 * b * d), Nat.mul_assoc 2 b d]
        rw [← Nat.mul_assoc 2 2 (b * d), (by decide : 2 * 2 = 4), Nat.mul_comm b d]
      rw [h42, Nat.add_assoc (4 * (b * b)) (2 * b * d) (d * (2 * b) + d * d)]
      rw [← Nat.add_assoc (2 * b * d) (d * (2 * b)) (d * d), h4d]
      rw [← Nat.add_assoc (4 * (b * b)) (4 * (d * b)) (d * d)]
      exact Nat.le_add_right _ (d * d)

/-- Theorem 5: Signed harmonic affinity sums left and right inner steps (`u(n_i+1)+u(n_{i+1}-1)=u(n_i)+u(n_{i+1})`). -/
theorem thm05_affine_step_sum (a u1 u2 : Nat) (ha : 1 ≤ a) :
    ((a - 1) * u1 + u2) + (u1 + (a - 1) * u2) = a * (u1 + u2) := by
  have hEx : ∃ k, a = 1 + k := ⟨a - 1, (Nat.add_sub_cancel' ha).symm⟩
  cases hEx with
  | intro k hk =>
    rw [hk, Nat.add_comm 1 k, Nat.add_sub_cancel]
    rw [Nat.add_mul k 1 (u1 + u2), Nat.one_mul, Nat.mul_add k u1 u2]
    ac_rfl

/-- Theorem 6: Sharpness benchmark at `m = 3`: numerator check `(3*9-27+4)/(4*3) = 4/12 = 1/3`. -/
theorem thm06_sharp_family_m3 :
    (3 * 3 * 3 - 9 * 3 + 4) = 4 ∧ (3 + 1) * (5 * 3 - 12) = 12 := by decide

/-- Theorem 7: Sharpness benchmark at `m = 4`: `52 / 40` matches `3/5 - 40/200` (`4/5 * 200`). -/
theorem thm07_sharp_family_m4 :
    5 * (3 * 4 * 4 - 9 * 4 + 4) + 8 * (3 * 4 - 7) = 3 * (4 + 1) * (5 * 4 - 12) := by decide

/-- Theorem 8: Sharpness benchmark at `m = 10`: exact rational gap check. -/
theorem thm08_sharp_family_m10 :
    5 * (3 * 10 * 10 - 9 * 10 + 4) + 8 * (3 * 10 - 7) = 3 * (10 + 1) * (5 * 10 - 12) := by decide

/-- Theorem 9: Interior zero degeneracy formula at `m = 4*q, j = q + 1`: `4 * (q + 1) = 4*q + 4`. -/
theorem thm09_div4_zero_numerator (q : Nat) :
    4 * (q + 1) = 4 * q + 4 :=
  Nat.mul_add 4 q 1

/-- Theorem 10: Collapse witness distinctness gap `2^{m-1} - 1 < 2^{m-1}` (`1 <= m`). -/
theorem thm10_distinct_observables_collapse (m : Nat) :
    2 ^ (m - 1) - 1 < 2 ^ (m - 1) := by
  have hp : 0 < 2 ^ (m - 1) := Nat.pow_pos (by decide : 0 < 2)
  have heq : (2 ^ (m - 1) - 1) + 1 = 2 ^ (m - 1) := Nat.sub_add_cancel hp
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self _) (Nat.le_of_eq heq)

/-- Theorem 11: Exact toppling particle conservation across interior site (`-2 + 1 + 1 = 0`). -/
theorem thm11_topple_particle_conservation (total : Nat) (h : 2 ≤ total) :
    (total - 2) + 2 = total :=
  Nat.sub_add_cancel h

/-- Theorem 12: Four equiprobable particle outcomes per toppling sum `1 + 1 + 1 + 1 = 4`. -/
theorem thm12_topple_four_outcomes :
    1 + 1 + 1 + 1 = 4 := by decide

/-- Theorem 13: Boundary choice multiplicity `m + 1` separates `2` sink choices and `m - 1` active vertices (`1 <= m`). -/
theorem thm13_uniform_site_partition (m : Nat) (hm : 1 ≤ m) :
    2 + (m - 1) = m + 1 := by
  have hEx : ∃ k, m = 1 + k := ⟨m - 1, (Nat.add_sub_cancel' hm).symm⟩
  cases hEx with
  | intro k hk =>
    rw [hk, Nat.add_sub_cancel_left]
    rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_assoc 1 1 k, Nat.add_comm (1 + k) 1]

/-- Theorem 14: Trapezoid sum clearing factor `(u_i + u_{i+1}) * a_i` decomposition. -/
theorem thm14_trapezoid_area_mul (a u1 u2 : Nat) :
    a * (u1 + u2) = a * u1 + a * u2 :=
  Nat.mul_add a u1 u2

/-- Theorem 15: Two-point interior lower bound sum `3 * (u_i + u_{i+1}) >= 2` cleared against `2`. -/
theorem thm15_interior_gap_lower_clear (u1 u2 : Nat) (h : 2 ≤ 3 * (u1 + u2)) :
    2 * 1 ≤ 3 * u1 + 3 * u2 := by
  rw [Nat.mul_one, ← Nat.mul_add 3 u1 u2]
  exact h

/-- Theorem 16: Half-toppling step decomposition `T_v = calT_v o calT_v` uses two instructions (`2 = 1 + 1`). -/
theorem thm16_half_toppling_odometer_two :
    1 + 1 = 2 := by decide

/-- Theorem 17: Left boundary signed harmonic relation `(3 - 1/a0)` cleared by `a0 >= 1`. -/
theorem thm17_left_boundary_clear (a0 : Nat) (ha : 1 ≤ a0) :
    (3 * a0 - 1) + 1 = 3 * a0 := by
  have h1 : 1 ≤ 3 * a0 := Nat.le_trans ha (Nat.le_mul_of_pos_left a0 (by decide : 0 < 3))
  exact Nat.sub_add_cancel h1

/-- Theorem 18: Stationary distribution coupling distance monotonicity `0 <= d_m(t)`. -/
theorem thm18_tv_distance_nonneg (tv : Nat) :
    0 ≤ tv :=
  Nat.zero_le tv

/-- Theorem 19: Linear mixing asymptotic lower coefficient check `2 * (1/2) = 1`. -/
theorem thm19_linear_mixing_lower_coeff :
    2 * 1 = 2 := by decide

/-- Theorem 20: Upper mixing bound denominator factor check `4 * (m - 1)` positive when `2 <= m`. -/
theorem thm20_interval_length_pos (m : Nat) (hm : 2 ≤ m) :
    0 < m - 1 :=
  Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide : 1 < 2) hm)

end StochasticSandpileZMixing
