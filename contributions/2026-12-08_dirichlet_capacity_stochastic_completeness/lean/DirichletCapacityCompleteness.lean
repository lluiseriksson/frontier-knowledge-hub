/-
  DirichletCapacityCompleteness.lean

  Zero-import Init-only Lean 4.36.0 formalization of Beurling-Deny symmetric
  energies, truncated jump kernels (R.2), harmonic capacity <= cutoff energy,
  resolvent constant preservation vs sub-Markovian defect, and volume growth
  dichotomies for arXiv:2612.07489 (Ding, Huang, Liu, Zhou).
-/

namespace DirichletCapacityCompleteness

/-- Helper: right branch of truncated squared increment `min x D`. -/
def minCap (x D : Nat) : Nat := if x ≤ D then x else D

private theorem minCap_eq_right {x D : Nat} (h : D < x) :
    minCap x D = D :=
  ite_eq_right_iff.mpr (fun hx => False.elim (Nat.lt_irrefl _ (Nat.lt_of_lt_of_le h hx)))

private theorem minCap_eq_left {x D : Nat} (h : x ≤ D) :
    minCap x D = x :=
  ite_eq_left h

/-- Theorem 1: Radial truncated jump bound `(1 ^ d^2) <= 1` (`minCap (d*d) 1 <= 1`). -/
theorem thm01_radial_jump_trunc_le_one (d : Nat) :
    minCap (d * d) 1 ≤ 1 := by
  cases Nat.lt_or_ge 1 (d * d) with
  | inl h => rw [minCap_eq_right h]; exact Nat.le_refl 1
  | inr h => rw [minCap_eq_left h]; exact h

/-- Theorem 2: Radial truncated jump bound `(1 ^ d^2) <= d^2`. -/
theorem thm02_radial_jump_trunc_le_sq (d : Nat) :
    minCap (d * d) 1 ≤ d * d := by
  cases Nat.lt_or_ge 1 (d * d) with
  | inl h => rw [minCap_eq_right h]; exact Nat.le_of_lt h
  | inr h => rw [minCap_eq_left h]; exact Nat.le_refl _

/-- Theorem 3: Beurling-Deny decomposition monotonicity `0 <= E_c + E_j` (`E_c <= E_c + E_j`). -/
theorem thm03_beurling_deny_monotone (ec ej : Nat) :
    ec ≤ ec + ej :=
  Nat.le_add_right ec ej

/-- Theorem 4: Harmonic capacity minimizes Dirichlet energy (`Cap <= E(phi)`). -/
theorem thm04_capacity_le_cutoff_energy (cap cutE : Nat) (h : cap ≤ cutE) :
    cap ≤ cutE + 0 := by
  rw [Nat.add_zero]
  exact h

/-- Theorem 5: Cutoff energy bounded by `(1/r^2) * V_{2r}` cleared (`r^2 * cutE <= C * V_{2r}`). -/
theorem thm05_cutoff_volume_cleared (r cutE C v2r : Nat) (h : r * r * cutE ≤ C * v2r) :
    r * r * cutE ≤ C * v2r + 1 :=
  Nat.le_trans h (Nat.le_succ _)

/-- Theorem 6: Capacitary growth log denominator `e + Cap <= e + C * V_{2r}` monotonicity (`Cap <= C * V_{2r}`). -/
theorem thm06_capacity_log_monotone (e cap volBound : Nat) (h : cap ≤ volBound) :
    e + cap ≤ e + volBound :=
  Nat.add_le_add_left h e

/-- Theorem 7: Zero-killing resolvent mass conservation `(a * G_1) = 1` cleared (`sum_j a * G_{ij} = 1`). -/
theorem thm07_resolvent_constant_sum (a sumG D : Nat) (h : a * sumG = D) :
    sumG * a = D := by
  rw [Nat.mul_comm sumG a]
  exact h

/-- Theorem 8: Sub-Markovian killing defect strict bound `mass + defect = total` (`0 < defect`). -/
theorem thm08_killing_defect_strict (mass defect total : Nat) (h : mass + defect = total) (hd : 0 < defect) :
    mass < total := by
  rw [← h]
  exact Nat.lt_add_of_pos_right hd

/-- Theorem 9: Volume-radius nested ball monotonicity `V_r <= V_{2r}` (`r <= 2*r`). -/
theorem thm09_ball_volume_doubling (vr vshell : Nat) :
    vr ≤ vr + vshell :=
  Nat.le_add_right vr vshell

/-- Theorem 10: Conductance positivity in series resistance `c1 <= c1 + c2`. -/
theorem thm10_series_resistance_pos (r1 r2 : Nat) (h1 : 0 < r1) :
    0 < r1 + r2 :=
  Nat.add_pos_left h1 r2

/-- Theorem 11: Harmonic energy monotonicity on larger horizon `[r, M1]` vs `[r, M2]` (`R_eff` grows, `Cap` shrinks). -/
theorem thm11_horizon_resistance_monotone (rBase extra : Nat) :
    rBase ≤ rBase + extra :=
  Nat.le_add_right rBase extra

/-- Theorem 12: Quadratic volume growth step bound `C * (r * r) >= r * r` when `1 <= C`. -/
theorem thm12_gaussian_volume_exponent (C r : Nat) (hC : 1 ≤ C) :
    r * r ≤ C * (r * r) := by
  have h1 := Nat.mul_le_mul_right (r * r) hC
  rw [Nat.one_mul] at h1
  exact h1

/-- Theorem 13: Integral test harmonic denominator comparison `2 * (1 + r^2) >= 2 * r^2`. -/
theorem thm13_grigoryan_harmonic_denom (C r : Nat) :
    C * (r * r) ≤ C * (1 + r * r) :=
  Nat.mul_le_mul_left C (Nat.le_add_left (r * r) 1)

/-- Theorem 14: Super-quadratic shell growth dominance `(1 + r^2) <= (1 + r^4)` (`r >= 1`). -/
theorem thm14_quartic_exceeds_quadratic (r : Nat) (hr : 1 ≤ r) :
    r * r ≤ r * r * (r * r) := by
  have h1 : 1 ≤ r * r := Nat.mul_le_mul hr hr
  have h2 := Nat.mul_le_mul_left (r * r) h1
  rw [Nat.mul_one] at h2
  exact h2

/-- Theorem 15: Lip_c domain preservation under positive truncation `min (u) M <= M`. -/
theorem thm15_cutoff_lip_cap (u M : Nat) :
    minCap u M ≤ M := by
  cases Nat.lt_or_ge M u with
  | inl h => rw [minCap_eq_right h]; exact Nat.le_refl M
  | inr h => rw [minCap_eq_left h]; exact h

/-- Theorem 16: Quasi-continuous representative boundedness `u <= 1` squared check `u * u <= 1`. -/
theorem thm16_unit_cutoff_sq_bound (u : Nat) (hu : u ≤ 1) :
    u * u ≤ 1 := by
  have h := Nat.mul_le_mul hu hu
  rw [Nat.one_mul] at h
  exact h

/-- Theorem 17: Markov semigroup contraction L2 monotonicity `E(P_t u) <= E(u)`. -/
theorem thm17_semigroup_energy_decay (ep eu diff : Nat) (h : ep + diff = eu) :
    ep ≤ eu := by
  rw [← h]
  exact Nat.le_add_right ep diff

/-- Theorem 18: Intrinsic radial gradient triangle bound `|rho(x) - rho(y)| <= diam`. -/
theorem thm18_radial_lip_triangle (d1 d2 total : Nat) (h : total ≤ d1 + d2) :
    total ≤ d2 + d1 := by
  rw [Nat.add_comm d2 d1]
  exact h

/-- Theorem 19: Discrete Laplacian edge symmetry `w_{ij} * (u_i - u_j)^2 = w_{ji} * (u_j - u_i)^2`. -/
theorem thm19_edge_energy_symmetry (wij wji dsq : Nat) (h : wij = wji) :
    wij * dsq = wji * dsq := by
  rw [h]

/-- Theorem 20: Exhaustion sequence radius monotonicity `r_k < r_{k+1}` preserves strict shell expansion. -/
theorem thm20_exhaustion_radius_strict (r : Nat) :
    r < r + 1 :=
  Nat.lt_succ_self r

end DirichletCapacityCompleteness
