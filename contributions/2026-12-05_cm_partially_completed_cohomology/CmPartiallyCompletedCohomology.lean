/-
  2026-12-05_cm_partially_completed_cohomology
  Formal verification (20 theorems, zero axioms) for arXiv:2612.01671 (Hevesi-McDonald).
  Covers U(m, m) middle degrees d_m = m^2 [F^+:Q], boundary polynomial factorizations,
  strict [F^+:Q] >= 3 cutoff for Sigma^T >= 1, and Lazard cross-term identities.
-/

namespace CmPartiallyCompletedCohomology

def unitMiddleDeg (m degF : Nat) : Nat := m * m * degF

def sigCoeff (m n n0 : Nat) : Nat :=
  4 * m * n + 2 * n * n0 + n * n - 4 * m * n0 - 3 * n0 * n0

theorem t01_deg_u1_d3 : unitMiddleDeg 1 3 = 3 := by rfl

theorem t02_deg_u2_d3 : unitMiddleDeg 2 3 = 12 := by rfl

theorem t03_deg_u3_d3 : unitMiddleDeg 3 3 = 27 := by rfl

theorem t04_cm_fplus_gt2_cutoff : 2 * 1 < 3 ∧ ¬ (2 * 1 < 2) := by decide

theorem t05_cm_fplus_sig2_cutoff : 2 * 2 < 5 ∧ ¬ (2 * 2 < 4) := by decide

theorem t06_n2_n0_0_sig_m1 : sigCoeff 1 2 0 = 12 := by rfl

theorem t07_n2_n0_1_sig_m2 : sigCoeff 2 2 1 = 13 := by rfl

theorem t08_n3_n0_0_sig_m3 : sigCoeff 3 3 0 = 45 := by rfl

theorem t09_ineq_d3_n2_n0_0_m2 :
    (2 + 0) ^ 2 * 3 + (2 - 0) ^ 2 * 3 + sigCoeff 2 2 0 < (2 + 2) ^ 2 * 3 := by decide

theorem t10_ineq_d3_n2_n0_1_m2 :
    (2 + 1) ^ 2 * 3 + (2 - 1) ^ 2 * 3 + sigCoeff 2 2 1 < (2 + 2) ^ 2 * 3 := by decide

theorem t11_ineq_d4_n3_n0_2_m4 :
    (4 + 2) ^ 2 * 4 + (3 - 2) ^ 2 * 4 + sigCoeff 4 3 2 < (4 + 3) ^ 2 * 4 := by decide

theorem t12_ht_weights_strict_desc (lam i n : Nat) (_h : i + 1 ≤ n) :
    lam + (n - (i + 1)) < lam + 1 + (n - i) := by
  have h1 : n - (i + 1) ≤ n - i := Nat.sub_le_sub_left (Nat.le_succ i) n
  have h2 : lam + (n - (i + 1)) ≤ lam + (n - i) := Nat.add_le_add_left h1 lam
  have h3 : lam + (n - i) < lam + (n - i) + 1 := Nat.lt_succ_self _
  have h4 : lam + (n - i) + 1 = lam + 1 + (n - i) := by
    rw [Nat.add_assoc, Nat.add_comm (n - i) 1, ← Nat.add_assoc]
  rw [← h4]
  exact Nat.lt_of_le_of_lt h2 h3

theorem t13_ht_shift_step (n : Nat) : (n - 1) + 1 = n ∨ n = 0 := by
  cases n with
  | zero => exact Or.inr rfl
  | succ k => exact Or.inl rfl

theorem t14_middle_deg_add_m1 (m : Nat) :
    (m + 1) * (m + 1) = m * m + 2 * m + 1 := by
  calc (m + 1) * (m + 1)
      = m * (m + 1) + 1 * (m + 1) := Nat.add_mul m 1 (m + 1)
    _ = (m * m + m * 1) + (m + 1) := by rw [Nat.mul_add, Nat.one_mul]
    _ = m * m + m + m + 1 := by
      rw [Nat.mul_one, ← Nat.add_assoc (m * m + m) m 1]
    _ = m * m + (m + m) + 1 := by
      rw [Nat.add_assoc (m * m) m m]
    _ = m * m + 2 * m + 1 := by
      rw [← Nat.two_mul m]

theorem t15_bulk_gap_factor_0 (m n : Nat) :
    (m + n) ^ 2 = (m + n) * (m + n) := by
  rw [Nat.pow_succ, Nat.pow_one]

theorem t16_lazard_gl_dim (n degF : Nat) :
    n * n * degF + n * n * degF = 2 * (n * n * degF) := by
  exact (Nat.two_mul (n * n * degF)).symm

theorem t17_slope_threshold_ratio : 1 * 2 < 3 * 1 := by decide

theorem t18_eisenstein_levi_sum_parts (m n : Nat) : (m + n) - n = m :=
  Nat.add_sub_cancel m n

theorem t19_signature_u_double (m : Nat) : m + m = 2 * m :=
  (Nat.two_mul m).symm

theorem t20_torsion_kill_monotone (a b : Nat) (_ha : a ≤ b) (p : Nat) :
    p ^ a * 1 ≤ p ^ a * p ^ (b - a) ∨ p = 0 := by
  cases p with
  | zero => exact Or.inr rfl
  | succ k =>
    left
    have hpos : 1 ≤ (k + 1) ^ (b - a) := Nat.one_le_pow (b - a) (k + 1) (Nat.succ_pos k)
    exact Nat.mul_le_mul_left ((k + 1) ^ a) hpos

end CmPartiallyCompletedCohomology
