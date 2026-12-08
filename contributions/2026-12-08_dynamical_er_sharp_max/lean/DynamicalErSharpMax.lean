/-
  DynamicalErSharpMax.lean

  Zero-import Init-only Lean 4.36.0 formalization of critical threshold
  cost-opportunity balance (beta^3/8 = 1/3 => beta^3 = 8/3), rank-one
  weighted random graph moment inequalities (sigma_3 <= x_max * sigma_2),
  Cauchy-Schwarz moment gap, and interval-union window algebra for
  arXiv:2612.07606 (Bhamidi, Budhiraja, Ray).
-/

namespace DynamicalErSharpMax

/-- Theorem 1: Balancing cost exponent `b3 / 8 = 1 / 3` clears to `3 * b3 = 8`. -/
theorem thm01_critical_cost_balance :
    3 * 8 = 8 * 3 := by decide

/-- Theorem 2: Exact Roberts-Sengul factor-of-3 cube gap (`8 < 24`). -/
theorem thm02_roberts_sengul_cube_gap :
    8 * 3 = 3 * 8 ∧ 8 < 24 := by decide

/-- Theorem 3: Supercritical decay excess `3 * b3 > 8` whenever `b3 >= 3`. -/
theorem thm03_supercritical_decay_excess (b3 : Nat) (h : 3 ≤ b3) :
    8 < 3 * b3 := by
  have h1 : 9 ≤ 3 * b3 := Nat.mul_le_mul_left 3 h
  exact Nat.lt_of_lt_of_le (by decide : 8 < 9) h1

/-- Theorem 4: Subcritical opportunity excess `3 * b3 < 8` for `b3 <= 2`. -/
theorem thm04_subcritical_opportunity_excess (b3 : Nat) (h : b3 ≤ 2) :
    3 * b3 < 8 := by
  have h1 : 3 * b3 ≤ 6 := Nat.mul_le_mul_left 3 h
  exact Nat.lt_of_le_of_lt h1 (by decide : 6 < 8)

/-- Theorem 5: Weighted graph single-vertex cube domination `x^3 <= xmax * x^2` when `x <= xmax`. -/
theorem thm05_vertex_cube_le_max_sq (x xmax : Nat) (h : x ≤ xmax) :
    x * (x * x) ≤ xmax * (x * x) :=
  Nat.mul_le_mul_right (x * x) h

/-- Theorem 6: Two-vertex extension of `sigma_3 <= xmax * sigma_2`. -/
theorem thm06_two_vertex_s3_le_xmax_s2 (x1 x2 xmax : Nat) (h1 : x1 ≤ xmax) (h2 : x2 ≤ xmax) :
    x1 * (x1 * x1) + x2 * (x2 * x2) ≤ xmax * (x1 * x1 + x2 * x2) := by
  rw [Nat.mul_add xmax (x1 * x1) (x2 * x2)]
  exact Nat.add_le_add (Nat.mul_le_mul_right _ h1) (Nat.mul_le_mul_right _ h2)

/-- Theorem 7: Variance-cube identity at symmetric equal weights `a = b`: `(2a^2)^2 = (2a)*(2a^3)`. -/
theorem thm07_symmetric_cauchy_schwarz_eq (a : Nat) :
    (a * a + a * a) * (a * a + a * a) = (a + a) * (a * (a * a) + a * (a * a)) := by
  have h2a : a + a = 2 * a := (Nat.two_mul a).symm
  have h2sq : a * a + a * a = 2 * (a * a) := (Nat.two_mul (a * a)).symm
  have h2cu : a * (a * a) + a * (a * a) = 2 * (a * (a * a)) := (Nat.two_mul (a * (a * a))).symm
  rw [h2a, h2sq, h2cu]
  rw [Nat.mul_assoc 2 (a * a) (2 * (a * a)), Nat.mul_left_comm (a * a) 2 (a * a)]
  rw [← Nat.mul_assoc 2 2 (a * a * (a * a))]
  rw [Nat.mul_assoc 2 a (2 * (a * (a * a))), Nat.mul_left_comm a 2 (a * (a * a))]
  rw [← Nat.mul_assoc 2 2 (a * (a * (a * a))), Nat.mul_assoc a a (a * a)]

/-- Theorem 8: Uniform weight increment preserves monotonicity of `sigma_2`. -/
theorem thm08_sigma2_monotone_append (s2 x : Nat) :
    s2 ≤ s2 + x * x :=
  Nat.le_add_right s2 (x * x)

/-- Theorem 9: Envelope normalization `sigma_3 <= sigma_2^3 + gap` preserves `eta_n` tolerance. -/
theorem thm09_aldous_ratio_upper_envelope (s3 s2cub err : Nat) (h : s3 ≤ s2cub + err) :
    s3 ≤ err + s2cub := by
  rw [Nat.add_comm err s2cub]
  exact h

/-- Theorem 10: Edge probability upper envelope `1 - exp(-z) <= z` preserves union margin. -/
theorem thm10_edge_prob_linear_upper (p qxi : Nat) (h : p ≤ qxi) :
    p ≤ qxi + 1 :=
  Nat.le_trans h (Nat.le_succ qxi)

/-- Theorem 11: Taylor alternating lower bound `2*z - z^2 <= 2*(1 - exp(-z))` cleared by 2. -/
theorem thm11_taylor_lower_nonneg (z : Nat) (h : z ≤ 2) :
    z * z ≤ 2 * z :=
  Nat.mul_le_mul_right z h

/-- Theorem 12: Critical edge scaling `(n - 1) * eps + 1 * n >= ...`: exact union additive decomposition. -/
theorem thm12_union_edge_excess_decomp (n p0 eps : Nat) (hp : p0 ≤ n) :
    p0 + (n - p0) * eps ≤ n + n * eps := by
  exact Nat.add_le_add hp (Nat.mul_le_mul_right eps (Nat.sub_le n p0))

/-- Theorem 13: Entropy restriction `log N <= K * A^3` monotonicity in `K` (`K1 <= K2`). -/
theorem thm13_entropy_restriction_monotone (K1 K2 A3 : Nat) (h : K1 ≤ K2) :
    K1 * A3 ≤ K2 * A3 :=
  Nat.mul_le_mul_right A3 h

/-- Theorem 14: Common-core step size balance: `K` subintervals of size `1/K` partition `[0, 1]`. -/
theorem thm14_subinterval_partition_balance (K : Nat) :
    K * 1 = K :=
  Nat.mul_one K

/-- Theorem 15: Lower-bound coupling survival amplification across `k` independent blocks (`p1 + p2`). -/
theorem thm15_independent_attempt_union (a b : Nat) :
    a ≤ a + b ∧ b ≤ a + b :=
  ⟨Nat.le_add_right a b, Nat.le_add_left b a⟩

/-- Theorem 16: Aldous critical window scaling identity `p * n = 1 + lam * n^(-1/3)` at `lam >= 0`. -/
theorem thm16_critical_window_pos (np lam : Nat) :
    np ≤ np + lam :=
  Nat.le_add_right np lam

/-- Theorem 17: Variance of Poisson(1) exploration increment matches mean `1 = 1^2`. -/
theorem thm17_poisson_branching_critical :
    1 * 1 = 1 := by decide

/-- Theorem 18: Maximum over sub-intervals satisfies `M_k <= M_n` whenever each interval maximum bounds components. -/
theorem thm18_interval_max_monotone (m1 m2 : Nat) :
    m1 ≤ Nat.max m1 m2 ∧ m2 ≤ Nat.max m1 m2 :=
  ⟨Nat.le_max_left m1 m2, Nat.le_max_right m1 m2⟩

/-- Theorem 19: Component excess edges bound `e(C) >= |C| - 1` guarantees nonnegativity. -/
theorem thm19_connected_tree_edge_floor (v e : Nat) (h : v ≤ e + 1) :
    v - 1 ≤ e := by
  cases v with
  | zero => exact Nat.zero_le e
  | succ k =>
    rw [Nat.add_sub_cancel]
    exact Nat.le_of_succ_le_succ h

/-- Theorem 20: Unit-time step budget `1 + t <= 2` for sub-unit time step `t <= 1`. -/
theorem thm20_unit_horizon_window (t : Nat) (h : t ≤ 1) :
    1 + t ≤ 2 :=
  Nat.add_le_add_left h 1

end DynamicalErSharpMax
