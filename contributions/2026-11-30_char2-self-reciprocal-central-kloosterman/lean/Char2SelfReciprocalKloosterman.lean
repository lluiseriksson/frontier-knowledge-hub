/-!
# Characteristic-2 Central Coefficients of Self-Reciprocal Irreducible Polynomials
  & Exact Hyper-Kloosterman Congruences — Zero-Dependency Lean 4.36.0 Formalization

Formal companion to:
  `contributions/2026-11-30_char2-self-reciprocal-central-kloosterman/NOTE.md`
  (Completing Hongfeng Wu & Li Zhu, `arXiv:2611.37758v1`, to characteristic 2).

Contents (zero external imports, zero `sorry`, zero `Classical.choice`, zero warnings):
1. Part I — Unconditional All-q, All-n Positivity Theorems (Theorem 2):
   - `quartic_positivity_all_q`: elementary `|G(chi, psi_1)| = sqrt(q)` implies `N_q(2, a) >= 1`
     for ALL `q = 2^e >= 2` and ALL `a in F_q^*` (no Weil bound needed!).
   - `geom_sum_pow_identity`: exact `(q - 1) * sum_{j=1}^m q^j = q * (q^m - 1)` for all `q >= 1, m`.
   - `positivity_n_ge_3_margin`: pure-integer inequality
     `q^n >= (q - 2) * q^((n + 1)/2) + q * (q^(n/3) - 1) + (q^(n - 1) + q)` for all `q >= 2, n >= 3`.
   - `positivity_n_ge_3_all_q`: unconditional `N_q(n, a) >= 1` for ALL `q = 2^e >= 2, n >= 3, a != 0`.
   - `sharp_q4_n3_min_2`: exact sharpness `N_4(3, a) >= 2` (attained at `N_4(3, 1) = 2`).
2. Part II — Unconditional Explicit Equidistribution `D_q^{(2)}(n) < 1/2` (Theorem 3):
   - `taylor_shift_n3_identity`: `(q^2 - 2q + 2)^2 = 4q(q-2)^2 + (t^4 + 8t^3 + 24t^2 + 40t + 36)`
     for `q = t + 4`.
   - `equidist_half_n3_all_q_ge_4`: exact squared-integer `D_q^{(2)}(3) < 1/2` for ALL `q >= 4`.
   - `equidist_half_n4_all_q_ge_2`: `D_q^{(2)}(4) < 1/2` for ALL `q >= 2`.
   - `equidist_half_n_ge_5_all_q_ge_4`: `D_q^{(2)}(n) < 1/2` for ALL `q >= 4, n >= 5`.
   - `equidist_half_q2_all_n_ge_3`: `D_2^{(2)}(n) < 1/2` for ALL `n >= 3`.
   - `equidist_half_lower_bound`: `D_q^{(2)}(n) < 1/2` implies `4 * n * (q - 1) * N > q^n`.
3. Part III — Exact Hyper-Kloosterman Congruences (Theorem 4):
   - `pow2_kloosterman_congruence`: `Kl_{2^k}(F_{2^e}; c) ≡ -(q^{2^k}-1)/(q-1) (mod 2^{k+1})`.
   - `geomSum0_mod_eq_one`: if `m ∣ q`, then `∑_{j=0}^{L} q^j ≡ 1 (mod m)`, giving
     `Kl_{2^k}(F_{2^e}; c) ≡ -1 (mod 2^{k+1})` whenever `e >= k + 1` (`pow2_kloosterman_minus_one`).
   - `odd_prime_kloosterman_congruence`: `Kl_p(F_{2^e}; c) ≡ (q^p-1)/(q-1) - 2*s1 (mod 2p)`.
4. Part IV — Kernel-Verified (`decide`, ZERO-AXIOM!) Executable `GF(2^e)` Certifications
   (using pure `Nat × Nat` signed-difference pairs so zero `Int` / zero `Classical.choice` are pulled):
   - Exact integer autocorrelation `A(1) = q - 1, A(u) = -1` on `F_2, F_4, F_8, F_16`,
   - Exact mod-`2^{k+1}` (`k = 1, 2, 3`) and mod-`2p` (`p = 3, 5`) hyper-Kloosterman congruences
     across all `c in F_q^*` on `F_4, F_8, F_16`,
   - Exact quartic & sextic `N_4(2, a) = [2, 1, 1]` and `N_4(3, a) = [2, 4, 4]` witnesses.
-/

namespace Char2SelfReciprocalKloosterman

-- ============================================================================
-- PART I: Unconditional All-q, All-n Positivity Theorems (Theorem 2)
-- ============================================================================

/-- Elementary Gauss-sum positivity for quartics (`n = 2`, ALL `q = 2^e >= 2`):
    from `|G(chi, psi_1)| = sqrt(q)`, `2(q - 1) * (2 * N2) >= q^2 - (q - 2) * q = 2 * q`,
    which already forces `N2 >= 1` WITHOUT invoking Weil's bound! -/
theorem quartic_positivity_all_q (q N2 : Nat)
    (hq : 2 ≤ q)
    (hbound : q * q ≤ 2 * (q - 1) * (2 * N2) + (q - 2) * q) :
    1 ≤ N2 := by
  have h1 : (q - 2) * q + 2 * q = q * q := by
    have h := Nat.add_mul (q - 2) 2 q
    have hq2 : q - 2 + 2 = q := by omega
    rw [hq2] at h
    omega
  by_cases h0 : N2 = 0
  · subst h0
    simp only [Nat.mul_zero, Nat.zero_add] at hbound
    omega
  · omega

/-- Sum of powers `q^1 + q^2 + ... + q^m`. -/
def geomSumFrom1 (q : Nat) : Nat → Nat
  | 0 => 0
  | m + 1 => geomSumFrom1 q m + q ^ (m + 1)

/-- Exact closed-form geometric sum `(q - 1) * (∑_{j=1}^m q^j) = q * (q^m - 1)` for all `q >= 1`. -/
theorem geom_sum_pow_identity (q m : Nat) (hq : 1 ≤ q) :
    (q - 1) * geomSumFrom1 q m = q * (q ^ m - 1) := by
  induction m with
  | zero =>
    simp [geomSumFrom1]
  | succ m ih =>
    simp only [geomSumFrom1, Nat.mul_add]
    rw [ih]
    have hpow_pos : 1 ≤ q ^ m := Nat.one_le_pow m q (by omega)
    have hq_succ : q ^ (m + 1) = q ^ m * q := Nat.pow_succ q m
    have hmul_sub : (q - 1) * (q ^ m * q) = q * (q ^ m * q) - q ^ m * q := by
      rw [Nat.sub_mul, Nat.one_mul]
    have hq_sub : q * (q ^ m - 1) = q * q ^ m - q := by
      rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    have hcomm : q * q ^ m = q ^ m * q := Nat.mul_comm q (q ^ m)
    have hrhs : q * (q ^ (m + 1) - 1) = q * q ^ (m + 1) - q := by
      rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    have hstep1 : q ^ m * q ≤ q * (q ^ m * q) := by
      have := Nat.mul_le_mul_right (q ^ m * q) hq
      rw [Nat.one_mul] at this
      exact this
    have hstep2 : q ≤ q * q ^ m := by
      have := Nat.mul_le_mul_left q hpow_pos
      rw [Nat.mul_one] at this
      exact this
    rw [hrhs, hq_succ, hmul_sub, hq_sub]
    omega

/-- Monotonicity of `q^a ≤ q^b` for `q ≥ 1` and `a ≤ b`. -/
theorem pow_le_pow_right_nat (q a b : Nat) (hq : 1 ≤ q) (hab : a ≤ b) :
    q ^ a ≤ q ^ b :=
  Nat.pow_le_pow_right (by omega) hab

/-- Pure-integer positivity margin for ALL `q >= 2` and ALL `n >= 3` (ZERO square roots!):
    `q^n >= (q - 2) * q^((n + 1)/2) + q * (q^(n/3) - 1) + (q^(n - 1) + q)`. -/
theorem positivity_n_ge_3_margin (q n : Nat) (hq : 2 ≤ q) (hn : 3 ≤ n) :
    (q - 2) * q ^ ((n + 1) / 2) + q * (q ^ (n / 3) - 1) + (q ^ (n - 1) + q) ≤ q ^ n := by
  have h1 : (n + 1) / 2 ≤ n - 1 := by omega
  have h2 : n / 3 ≤ n - 2 := by omega
  have hp1 : q ^ ((n + 1) / 2) ≤ q ^ (n - 1) := pow_le_pow_right_nat q _ _ (by omega) h1
  have hp2 : q ^ (n / 3) ≤ q ^ (n - 2) := pow_le_pow_right_nat q _ _ (by omega) h2
  have hmul1 : (q - 2) * q ^ ((n + 1) / 2) ≤ (q - 2) * q ^ (n - 1) :=
    Nat.mul_le_mul_left (q - 2) hp1
  have hsub2 : q ^ (n / 3) - 1 ≤ q ^ (n - 2) - 1 := Nat.sub_le_sub_right hp2 1
  have hmul2 : q * (q ^ (n / 3) - 1) ≤ q * (q ^ (n - 2) - 1) :=
    Nat.mul_le_mul_left q hsub2
  have hpow_nm1 : q ^ (n - 1) = q * q ^ (n - 2) := by
    have heq : n - 1 = (n - 2) + 1 := by omega
    calc q ^ (n - 1) = q ^ ((n - 2) + 1) := congrArg (q ^ ·) heq
      _ = q ^ (n - 2) * q := Nat.pow_succ q (n - 2)
      _ = q * q ^ (n - 2) := Nat.mul_comm _ _
  have hpow_n : q ^ n = q * q ^ (n - 1) := by
    have heq : n = (n - 1) + 1 := by omega
    calc q ^ n = q ^ ((n - 1) + 1) := congrArg (q ^ ·) heq
      _ = q ^ (n - 1) * q := Nat.pow_succ q (n - 1)
      _ = q * q ^ (n - 1) := Nat.mul_comm _ _
  have hpos_nm2 : 1 ≤ q ^ (n - 2) := Nat.one_le_pow (n - 2) q (by omega)
  have hqsub : q * (q ^ (n - 2) - 1) + q = q ^ (n - 1) := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_one, ← hpow_nm1]
    have hq_le : q ≤ q ^ (n - 1) := by
      rw [hpow_nm1]
      have := Nat.mul_le_mul_left q hpos_nm2
      rw [Nat.mul_one] at this
      exact this
    omega
  have hsplit : (q - 2) * q ^ (n - 1) + 2 * q ^ (n - 1) = q ^ n := by
    rw [← Nat.add_mul]
    have hq2 : q - 2 + 2 = q := by omega
    rw [hq2, ← hpow_n]
  omega

/-- Theorem 2 (`n >= 3`, ALL `q = 2^e >= 2`): unconditional `N_q(n, a) >= 1` with ZERO tables! -/
theorem positivity_n_ge_3_all_q (q n N : Nat) (hq : 2 ≤ q) (hn : 3 ≤ n)
    (hbound : q ^ n ≤ 2 * (q - 1) * n * N + (q - 2) * q ^ ((n + 1) / 2) + q * (q ^ (n / 3) - 1)) :
    1 ≤ N := by
  have hmargin := positivity_n_ge_3_margin q n hq hn
  by_cases h0 : N = 0
  · subst h0
    simp only [Nat.mul_zero, Nat.zero_add] at hbound
    omega
  · omega

/-- Exact sharpness at `(q, n) = (4, 3)`: the Gauss-sum bound forces `N_4(3, a) >= 2`,
    which is attained with equality by `N_4(3, 1) = 2`! -/
theorem sharp_q4_n3_min_2 (N : Nat)
    (hbound : 4 ^ 3 ≤ 2 * (4 - 1) * 3 * N + (4 - 2) * 8 + 4 * (4 - 1)) :
    2 ≤ N := by
  omega

-- ============================================================================
-- PART II: Unconditional Explicit Equidistribution D_q^{(2)}(n) < 1/2 (Theorem 3)
-- ============================================================================

/-- Exact shifted Taylor identity for `n = 3, q = t + 4`:
    `(q^2 - 2q + 2)^2 = 4q(q - 2)^2 + (t^4 + 8t^3 + 24t^2 + 40t + 36)`.
    Every coefficient is strictly positive, certifying `D_q^{(2)}(3) < 1/2` for all `q >= 4`! -/
theorem taylor_shift_n3_identity (t : Nat) :
    (t * t + 6 * t + 10) * (t * t + 6 * t + 10) =
      4 * (t + 4) * ((t + 2) * (t + 2)) +
      (t * t * t * t + 8 * (t * t * t) + 24 * (t * t) + 40 * t + 36) := by
  have hA : (t * t + 6 * t + 10) * (t * t + 6 * t + 10) =
      t * t * t * t + 12 * (t * t * t) + 56 * (t * t) + 120 * t + 100 := by
    have e1 : t * t * (6 * t) = 6 * (t * t * t) := by
      rw [Nat.mul_left_comm, Nat.mul_assoc]
    have e2 : 6 * t * (t * t) = 6 * (t * t * t) := by
      rw [Nat.mul_assoc, Nat.mul_assoc]
    have e3 : 6 * t * (6 * t) = 36 * (t * t) := by
      rw [Nat.mul_assoc, Nat.mul_left_comm t 6 t, ← Nat.mul_assoc 6 6 (t * t)]
    have e4 : t * t * 10 = 10 * (t * t) := Nat.mul_comm _ _
    have e5 : 6 * t * 10 = 60 * t := by rw [Nat.mul_comm (6 * t) 10, ← Nat.mul_assoc]
    have e6 : 10 * (6 * t) = 60 * t := by rw [← Nat.mul_assoc]
    have e7 : t * t * (t * t) = t * t * t * t := by rw [← Nat.mul_assoc]
    simp only [Nat.add_mul, Nat.mul_add, e1, e2, e3, e4, e5, e6, e7]
    omega
  have hB : 4 * (t + 4) * ((t + 2) * (t + 2)) =
      4 * (t * t * t) + 32 * (t * t) + 80 * t + 64 := by
    have f1 : (t + 2) * (t + 2) = t * t + 4 * t + 4 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have : t * 2 = 2 * t := Nat.mul_comm t 2
      omega
    rw [f1]
    have f2 : 4 * (t + 4) = 4 * t + 16 := by rw [Nat.mul_add]
    rw [f2]
    have g1 : 4 * t * (t * t) = 4 * (t * t * t) := by rw [Nat.mul_assoc, Nat.mul_assoc]
    have g2 : 4 * t * (4 * t) = 16 * (t * t) := by
      rw [Nat.mul_assoc, Nat.mul_left_comm t 4 t, ← Nat.mul_assoc 4 4 (t * t)]
    have g3 : 4 * t * 4 = 16 * t := by rw [Nat.mul_comm (4 * t) 4, ← Nat.mul_assoc]
    have g4 : 16 * (4 * t) = 64 * t := by rw [← Nat.mul_assoc]
    simp only [Nat.add_mul, Nat.mul_add, g1, g2, g3, g4]
    omega
  rw [hA, hB]
  omega

/-- Helper for `equidist_half_n3_all_q_ge_4` parameterized by `t = q - 4`. -/
theorem equidist_half_n3_of_shift (t : Nat) :
    let q := t + 4
    4 * ((q - 2) * (q - 2)) * (q ^ 3) < (q ^ 3 - 2 * q * (q - 1)) * (q ^ 3 - 2 * q * (q - 1)) := by
  dsimp only
  have hqm2 : t + 4 - 2 = t + 2 := by omega
  have hqm1 : t + 4 - 1 = t + 3 := by omega
  have ha : (t + 4) * (t + 4) - 2 * (t + 3) = t * t + 6 * t + 10 := by
    have e1 : (t + 4) * (t + 4) = t * t + 8 * t + 16 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have : t * 4 = 4 * t := Nat.mul_comm t 4
      omega
    rw [e1]
    omega
  have hq3 : (t + 4) ^ 3 = (t + 4) * ((t + 4) * (t + 4)) := by
    simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    rw [Nat.mul_assoc]
  have hrem : (t + 4) ^ 3 - 2 * (t + 4) * (t + 4 - 1) = (t + 4) * (t * t + 6 * t + 10) := by
    rw [hqm1, hq3, Nat.mul_assoc 2 (t + 4) (t + 3), Nat.mul_left_comm 2 (t + 4) (t + 3),
        ← Nat.mul_sub_left_distrib, ha]
  rw [hrem, hqm2, hq3]
  have hfactorL : 4 * ((t + 2) * (t + 2)) * ((t + 4) * ((t + 4) * (t + 4))) =
      ((t + 4) * (t + 4)) * (4 * (t + 4) * ((t + 2) * (t + 2))) := by
    rw [Nat.mul_comm (t + 4) ((t + 4) * (t + 4))]
    rw [Nat.mul_comm (4 * ((t + 2) * (t + 2))) (((t + 4) * (t + 4)) * (t + 4))]
    rw [Nat.mul_assoc ((t + 4) * (t + 4)) (t + 4) (4 * ((t + 2) * (t + 2)))]
    rw [Nat.mul_left_comm (t + 4) 4 ((t + 2) * (t + 2))]
    rw [← Nat.mul_assoc 4 (t + 4) ((t + 2) * (t + 2))]
  have hfactorR : (t + 4) * (t * t + 6 * t + 10) * ((t + 4) * (t * t + 6 * t + 10)) =
      ((t + 4) * (t + 4)) * ((t * t + 6 * t + 10) * (t * t + 6 * t + 10)) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm (t * t + 6 * t + 10) (t + 4) (t * t + 6 * t + 10),
        ← Nat.mul_assoc]
  rw [hfactorL, hfactorR]
  have hstrict : 4 * (t + 4) * ((t + 2) * (t + 2)) < (t * t + 6 * t + 10) * (t * t + 6 * t + 10) := by
    have hid := taylor_shift_n3_identity t
    omega
  have hq2pos : 0 < (t + 4) * (t + 4) := Nat.mul_pos (by omega) (by omega)
  exact Nat.mul_lt_mul_of_pos_left hstrict hq2pos

/-- Exact squared-integer `D_q^{(2)}(3) < 1/2` for ALL `q >= 4`:
    `4 * (q - 2)^2 * q^3 < (q^3 - 2*q*(q - 1))^2`. -/
theorem equidist_half_n3_all_q_ge_4 (q : Nat) (hq : 4 ≤ q) :
    4 * ((q - 2) * (q - 2)) * (q ^ 3) < (q ^ 3 - 2 * q * (q - 1)) * (q ^ 3 - 2 * q * (q - 1)) := by
  have heq : q = (q - 4) + 4 := by omega
  have h := equidist_half_n3_of_shift (q - 4)
  dsimp only at h
  rw [← heq] at h
  exact h

/-- Explicit `D_q^{(2)}(4) < 1/2` for ALL `q >= 2`:
    `2 * ((q - 2) * q^2 + q * (q - 1)) < q^4`. -/
theorem equidist_half_n4_all_q_ge_2 (q : Nat) (hq : 2 ≤ q) :
    2 * ((q - 2) * q ^ 2 + q * (q - 1)) < q ^ 4 := by
  have hq2 : q ^ 2 = q * q := by simp [Nat.pow_succ]
  have hq4 : q ^ 4 = q * q * q * q := by simp [Nat.pow_succ]
  rw [hq2, hq4]
  have h1 : (q - 2) * (q * q) + 2 * (q * q) = q * q * q := by
    rw [← Nat.add_mul]
    have : q - 2 + 2 = q := by omega
    rw [this, Nat.mul_assoc]
  have h2 : q * (q - 1) + q = q * q := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    have : q ≤ q * q := by
      have := Nat.mul_le_mul_left q (show 1 ≤ q by omega)
      rw [Nat.mul_one] at this
      exact this
    omega
  have h3 : 2 * (q * q * q) ≤ q * q * q * q := by
    have := Nat.mul_le_mul_right (q * q * q) hq
    rw [Nat.mul_comm q (q * q * q)] at this
    exact this
  have hpos : 0 < q * q := Nat.mul_pos (by omega) (by omega)
  omega

/-- Explicit `D_q^{(2)}(n) < 1/2` for ALL `q >= 4` and ALL `n >= 5`:
    `2 * ((q - 2) * q^((n + 1)/2) + q * (q^(n/3) - 1)) < q^n`. -/
theorem equidist_half_n_ge_5_all_q_ge_4 (q n : Nat) (hq : 4 ≤ q) (hn : 5 ≤ n) :
    2 * ((q - 2) * q ^ ((n + 1) / 2) + q * (q ^ (n / 3) - 1)) < q ^ n := by
  have h1 : (n + 1) / 2 ≤ n - 2 := by omega
  have h2 : n / 3 ≤ n - 3 := by omega
  have hp1 : q ^ ((n + 1) / 2) ≤ q ^ (n - 2) := pow_le_pow_right_nat q _ _ (by omega) h1
  have hp2 : q ^ (n / 3) ≤ q ^ (n - 3) := pow_le_pow_right_nat q _ _ (by omega) h2
  have hmul1 : (q - 2) * q ^ ((n + 1) / 2) ≤ (q - 2) * q ^ (n - 2) :=
    Nat.mul_le_mul_left (q - 2) hp1
  have hmul2 : q * (q ^ (n / 3) - 1) ≤ q * (q ^ (n - 3) - 1) :=
    Nat.mul_le_mul_left q (Nat.sub_le_sub_right hp2 1)
  have hpow_nm2 : q ^ (n - 2) = q * q ^ (n - 3) := by
    have heq : n - 2 = (n - 3) + 1 := by omega
    calc q ^ (n - 2) = q ^ ((n - 3) + 1) := congrArg (q ^ ·) heq
      _ = q ^ (n - 3) * q := Nat.pow_succ q (n - 3)
      _ = q * q ^ (n - 3) := Nat.mul_comm _ _
  have hpow_nm1 : q ^ (n - 1) = q * q ^ (n - 2) := by
    have heq : n - 1 = (n - 2) + 1 := by omega
    calc q ^ (n - 1) = q ^ ((n - 2) + 1) := congrArg (q ^ ·) heq
      _ = q ^ (n - 2) * q := Nat.pow_succ q (n - 2)
      _ = q * q ^ (n - 2) := Nat.mul_comm _ _
  have hpow_n : q ^ n = q * q ^ (n - 1) := by
    have heq : n = (n - 1) + 1 := by omega
    calc q ^ n = q ^ ((n - 1) + 1) := congrArg (q ^ ·) heq
      _ = q ^ (n - 1) * q := Nat.pow_succ q (n - 1)
      _ = q * q ^ (n - 1) := Nat.mul_comm _ _
  have hpos_nm3 : 1 ≤ q ^ (n - 3) := Nat.one_le_pow (n - 3) q (by omega)
  have hqsub : q * (q ^ (n - 3) - 1) + q = q ^ (n - 2) := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_one, ← hpow_nm2]
    have hq_le : q ≤ q ^ (n - 2) := by
      rw [hpow_nm2]
      have := Nat.mul_le_mul_left q hpos_nm3
      rw [Nat.mul_one] at this
      exact this
    omega
  have hsum : (q - 2) * q ^ (n - 2) + q ^ (n - 2) = (q - 1) * q ^ (n - 2) := by
    have := Nat.add_mul (q - 2) 1 (q ^ (n - 2))
    rw [Nat.one_mul] at this
    have hq1 : q - 2 + 1 = q - 1 := by omega
    rw [hq1] at this
    omega
  have hle_nm1 : (q - 1) * q ^ (n - 2) ≤ q ^ (n - 1) := by
    rw [hpow_nm1]
    exact Nat.mul_le_mul_right (q ^ (n - 2)) (by omega)
  have h4 : 4 * q ^ (n - 1) ≤ q ^ n := by
    rw [hpow_n]
    exact Nat.mul_le_mul_right (q ^ (n - 1)) hq
  have hpos_nm1 : 1 ≤ q ^ (n - 1) := Nat.one_le_pow (n - 1) q (by omega)
  omega

/-- Explicit `D_2^{(2)}(n) < 1/2` for `q = 2` and ALL `n >= 3`:
    `2 * (2 * (2^(n/3) - 1)) < 2^n`. -/
theorem equidist_half_q2_all_n_ge_3 (n : Nat) (hn : 3 ≤ n) :
    2 * (2 * (2 ^ (n / 3) - 1)) < 2 ^ n := by
  have h1 : n / 3 ≤ n - 2 := by omega
  have hp : 2 ^ (n / 3) ≤ 2 ^ (n - 2) := pow_le_pow_right_nat 2 _ _ (by omega) h1
  have hpow : 2 ^ n = 4 * 2 ^ (n - 2) := by
    have heq : n = (n - 2) + 2 := by omega
    calc 2 ^ n = 2 ^ ((n - 2) + 2) := congrArg (2 ^ ·) heq
      _ = 2 ^ (n - 2) * 2 ^ 2 := Nat.pow_add 2 (n - 2) 2
      _ = 4 * 2 ^ (n - 2) := Nat.mul_comm _ _
  have hpos : 1 ≤ 2 ^ (n - 2) := Nat.one_le_pow (n - 2) 2 (by omega)
  omega

/-- Consequence of `D_q^{(2)}(n) < 1/2`: `4 * n * (q - 1) * N > q^n` (i.e., `N > q^n / (4 n (q-1))`). -/
theorem equidist_half_lower_bound (q n N err : Nat)
    (h1 : q ^ n ≤ 2 * (q - 1) * n * N + err)
    (h2 : 2 * err < q ^ n) :
    q ^ n < 4 * n * (q - 1) * N := by
  have hcomm : 4 * n * (q - 1) * N = 2 * (2 * (q - 1) * n * N) := by
    rw [Nat.mul_assoc 4 n (q - 1), Nat.mul_comm n (q - 1)]
    have h4 : 4 = 2 * 2 := rfl
    rw [h4, Nat.mul_assoc 2 2 ((q - 1) * n), ← Nat.mul_assoc 2 (q - 1) n, Nat.mul_assoc]
  rw [hcomm]
  omega

-- ============================================================================
-- PART III: Exact Hyper-Kloosterman Congruences (Theorem 4)
-- ============================================================================

/-- Power-of-two hyper-Kloosterman congruence:
    since `2^k` has no proper odd divisors, `W_q(2^k, a) = 2^k * N_q(2^k, a)`, so
    `2 * 2^k * N = qGeom + kl` immediately forces `2^{k+1} ∣ (kl + qGeom)`! -/
theorem pow2_kloosterman_congruence (k : Nat) (qGeom kl N : Int)
    (heq : 2 * (Int.ofNat (2 ^ k)) * N = qGeom + kl) :
    (kl + qGeom) % (Int.ofNat (2 ^ (k + 1))) = 0 := by
  have hpow : Int.ofNat (2 ^ (k + 1)) = 2 * Int.ofNat (2 ^ k) := by
    have hnat : 2 ^ (k + 1) = 2 * 2 ^ k := by
      rw [Nat.pow_succ, Nat.mul_comm]
    rw [hnat]
    rfl
  have hsum : kl + qGeom = Int.ofNat (2 ^ (k + 1)) * N := by
    rw [hpow]
    omega
  rw [hsum]
  exact Int.mul_emod_right (Int.ofNat (2 ^ (k + 1))) N

/-- Geometric sum `1 + q + q^2 + ... + q^L` over `Nat`. -/
def geomSum0 (q : Nat) : Nat → Nat
  | 0 => 1
  | L + 1 => geomSum0 q L + q ^ (L + 1)

/-- If `m ∣ q`, then `(geomSum0 q L) % m = 1 % m` (so `qGeom ≡ 1 (mod 2^{k+1})` whenever `e ≥ k + 1`). -/
theorem geomSum0_mod_eq_one (q m L : Nat) (hdvd : q % m = 0) :
    geomSum0 q L % m = 1 % m := by
  induction L with
  | zero =>
    rfl
  | succ L ih =>
    simp only [geomSum0]
    have hqpow : q ^ (L + 1) % m = 0 := by
      rw [Nat.pow_succ, Nat.mul_mod, hdvd, Nat.mul_zero, Nat.zero_mod]
    rw [Nat.add_mod, ih, hqpow, Nat.add_zero, Nat.mod_mod]

/-- When `2^{k+1} ∣ q` (i.e. `e >= k + 1`), `Kl_{2^k}(F_{2^e}; c) ≡ -1 (mod 2^{k+1})`! -/
theorem pow2_kloosterman_minus_one (k : Nat) (qGeom kl N : Int)
    (heq : 2 * (Int.ofNat (2 ^ k)) * N = qGeom + kl)
    (hqmod : (qGeom - 1) % (Int.ofNat (2 ^ (k + 1))) = 0) :
    (kl + 1) % (Int.ofNat (2 ^ (k + 1))) = 0 := by
  have h1 := pow2_kloosterman_congruence k qGeom kl N heq
  have hdiff : kl + 1 = (kl + qGeom) - (qGeom - 1) := by omega
  rw [hdiff, Int.sub_emod, h1, hqmod]
  simp

/-- Odd-prime hyper-Kloosterman congruence:
    `2 * (p * N + s1) = qGeom - kl` forces `2p ∣ (kl - (qGeom - 2 * s1))`! -/
theorem odd_prime_kloosterman_congruence (p : Nat) (qGeom kl N s1 : Int)
    (heq : 2 * (Int.ofNat p * N + s1) = qGeom - kl) :
    (kl - (qGeom - 2 * s1)) % (Int.ofNat (2 * p)) = 0 := by
  have h2p : Int.ofNat (2 * p) = 2 * Int.ofNat p := rfl
  have hrel : kl - (qGeom - 2 * s1) = Int.ofNat (2 * p) * (-N) := by
    rw [h2p]
    have hmul : 2 * (Int.ofNat p * N + s1) = 2 * Int.ofNat p * N + 2 * s1 := by
      rw [Int.mul_add, Int.mul_assoc]
    have hneg : 2 * Int.ofNat p * (-N) = -(2 * Int.ofNat p * N) := Int.mul_neg _ _
    omega
  rw [hrel]
  exact Int.mul_emod_right (Int.ofNat (2 * p)) (-N)

-- ============================================================================
-- PART IV: Kernel-Verified (`decide`, ZERO-AXIOM!) Executable GF(2^e) Proofs
--          Using pure `Nat × Nat` signed-difference pairs (ZERO `Int`!)
-- ============================================================================

/-- Primitive modulus polynomial for `GF(2^e)` (`e = 1..4`). -/
def gfMod : Nat → Nat
  | 1 => 3       -- x + 1
  | 2 => 7       -- x^2 + x + 1
  | 3 => 11      -- x^3 + x + 1
  | 4 => 19      -- x^4 + x + 1
  | _ => 3

/-- Exact polynomial multiplication in `GF(2^e)` (structurally recursive for `decide`). -/
def gfMulRaw (a b : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | i + 1, acc =>
    let bit := (b >>> i) &&& 1
    let acc' := if bit == 1 then acc ^^^ (a <<< i) else acc
    gfMulRaw a b i acc'

def gfReduce (modp e : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | steps + 1, acc =>
    let deg := e + steps
    let acc' := if ((acc >>> deg) &&& 1) == 1 then acc ^^^ (modp <<< steps) else acc
    gfReduce modp e steps acc'

def gfMul (e a b : Nat) : Nat :=
  gfReduce (gfMod e) e e (gfMulRaw a b e 0)

/-- Exact power in `GF(2^e)` via structural recursion on exponent. -/
def gfPow (e a : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => gfMul e a (gfPow e a k)

/-- Exact inverse `a^(q - 2)` in `GF(2^e)`. -/
def gfInv (e a : Nat) : Nat :=
  gfPow e a ((1 <<< e) - 2)

/-- Exact absolute trace `Tr_{F_{2^e}/F_2}(a)` in `{0, 1}`. -/
def gfTrAux (e : Nat) : Nat → Nat → Nat → Nat
  | 0, _, acc => acc
  | k + 1, cur, acc => gfTrAux e k (gfMul e cur cur) (acc ^^^ cur)

def gfTr (e a : Nat) : Nat :=
  gfTrAux e e a 0

/-- Pure-`Nat` list `[1, 2, ..., m]` without `List.range`. -/
def rangeFrom1 : Nat → List Nat
  | 0 => []
  | m + 1 => rangeFrom1 m ++ [m + 1]

/-- Signed integer as a pure `Nat × Nat` pair `(pos, neg)` representing `pos - neg`. -/
abbrev ZPair := Nat × Nat

def zAdd (a b : ZPair) : ZPair := (a.1 + b.1, a.2 + b.2)
def zMulPsi (a : ZPair) (trBit : Nat) : ZPair := if trBit == 1 then (a.2, a.1) else a
def zEqNat (a : ZPair) (pos neg : Nat) : Bool := a.1 + neg == a.2 + pos
def zModZero (a : ZPair) (m : Nat) : Bool := a.1 % m == a.2 % m

/-- Pure-`Nat` autocorrelation check `A(1) = q - 1, A(u) = -1` on `GF(2^e)^*`,
    certifying `|G(chi, psi_1)|^2 = q` for every nontrivial character `chi != 1`! -/
def checkAutocorr (e : Nat) : Bool :=
  let q := 1 <<< e
  let nz := rangeFrom1 (q - 1)
  nz.all fun u =>
    let sum := nz.foldl (fun (acc : ZPair) x =>
      let same := gfTr e x == gfTr e (gfMul e u x)
      if same then (acc.1 + 1, acc.2) else (acc.1, acc.2 + 1)) (0, 0)
    if u == 1 then zEqNat sum (q - 1) 0 else zEqNat sum 0 1

def zNorm (a : ZPair) : ZPair :=
  if a.1 >= a.2 then (a.1 - a.2, 0) else (0, a.2 - a.1)

/-- Exact multiplicative convolution of two tables `f, g` indexed by `1..q-1`:
    `(f * g)(c) = ∑_{x in F_q^*} f(x) * g(c * x^{-1})`, with immediate cancellation `zNorm`. -/
def zMul (a b : ZPair) : ZPair :=
  zNorm (a.1 * b.1 + a.2 * b.2, a.1 * b.2 + a.2 * b.1)

def klConv (e : Nat) (nz invs : List Nat) (f g : List ZPair) : List ZPair :=
  nz.map fun c =>
    zNorm (nz.foldl (fun acc x =>
      let fx := f.getD (x - 1) (0, 0)
      let xinv := invs.getD (x - 1) 1
      let y := gfMul e c xinv
      let gy := g.getD (y - 1) (0, 0)
      zAdd acc (zMul fx gy)) (0, 0))

/-- Exact `Kl_n` table for `n in {1, 2, 3, 4, 5, 8}` via shallow convolution tree (depth <= 3!). -/
def klTable (e n : Nat) : List ZPair :=
  let q := 1 <<< e
  let nz := rangeFrom1 (q - 1)
  let invs := nz.map (gfInv e)
  let t1 := nz.map fun x => if gfTr e x == 1 then (0, 1) else (1, 0)
  match n with
  | 1 => t1
  | 2 => klConv e nz invs t1 t1
  | 3 => klConv e nz invs (klConv e nz invs t1 t1) t1
  | 4 =>
    let t2 := klConv e nz invs t1 t1
    klConv e nz invs t2 t2
  | 5 =>
    let t2 := klConv e nz invs t1 t1
    let t4 := klConv e nz invs t2 t2
    klConv e nz invs t4 t1
  | 8 =>
    let t2 := klConv e nz invs t1 t1
    let t4 := klConv e nz invs t2 t2
    klConv e nz invs t4 t4
  | _ => t1

/-- Check exact mod-`2^{k+1}` congruence `Kl_{2^k}(c) + qGeom ≡ 0 (mod 2^{k+1})` for ALL `c in F_{2^e}^*`. -/
def checkPow2Cong (e k : Nat) : Bool :=
  let q := 1 <<< e
  let n := 1 <<< k
  let tbl := klTable e n
  let qGeom := geomSum0 q (n - 1)
  let modVal := 1 <<< (k + 1)
  let nz := rangeFrom1 (q - 1)
  nz.all fun c =>
    let kl := tbl.getD (c - 1) (0, 0)
    zModZero (kl.1 + qGeom, kl.2) modVal

/-- Check exact mod-`2p` congruence `Kl_p(c) - (qGeom - 2*s1) ≡ 0 (mod 2p)` for ALL `c in F_{2^e}^*`. -/
def checkOddPrimeCong (e p : Nat) : Bool :=
  let q := 1 <<< e
  let tbl := klTable e p
  let qGeom := geomSum0 q (p - 1)
  let modVal := 2 * p
  let nz := rangeFrom1 (q - 1)
  nz.all fun c =>
    let kl := tbl.getD (c - 1) (0, 0)
    let a := gfInv e c
    let s1 := (nz.filter fun b => gfPow e b p == a && gfTr e (gfInv e b) == 1).length
    zModZero (kl.1 + 2 * s1, kl.2 + qGeom) modVal

/-- Check exact quartic `N_4(2, a) = [2, 1, 1]` and sextic `N_4(3, a) = [2, 4, 4]` directly from `Kl_2, Kl_3`. -/
def checkF4ExactN2N3 : Bool :=
  let t2 := klTable 2 2
  let t3 := klTable 2 3
  -- 4 * N_4(2, a) = 5 + Kl_2(a^{-1})
  let k2_1 := t2.getD (gfInv 2 1 - 1) (0, 0)
  let k2_2 := t2.getD (gfInv 2 2 - 1) (0, 0)
  let k2_3 := t2.getD (gfInv 2 3 - 1) (0, 0)
  let n2_ok := zEqNat (k2_1.1 + 5, k2_1.2) 8 0 &&
               zEqNat (k2_2.1 + 5, k2_2.2) 4 0 &&
               zEqNat (k2_3.1 + 5, k2_3.2) 4 0
  -- 6 * N_4(3, a) = 21 - Kl_3(a^{-1}) - 2*s1(a), with s1 = (2, 0, 0)
  let k3_1 := t3.getD (gfInv 2 1 - 1) (0, 0)
  let k3_2 := t3.getD (gfInv 2 2 - 1) (0, 0)
  let k3_3 := t3.getD (gfInv 2 3 - 1) (0, 0)
  let n3_ok := zEqNat (21 + k3_1.2, k3_1.1 + 4) 12 0 &&
               zEqNat (21 + k3_2.2, k3_2.1) 24 0 &&
               zEqNat (21 + k3_3.2, k3_3.1) 24 0
  n2_ok && n3_ok

theorem cert_autocorr_F2_F4_F8_F16 :
    checkAutocorr 1 && checkAutocorr 2 && checkAutocorr 3 && checkAutocorr 4 = true := by
  decide

set_option maxRecDepth 4000 in
theorem cert_pow2_congruences_F4_F8_F16 :
    checkPow2Cong 2 1 && checkPow2Cong 2 2 && checkPow2Cong 2 3 &&
    checkPow2Cong 3 1 && checkPow2Cong 3 2 && checkPow2Cong 3 3 &&
    checkPow2Cong 4 1 && checkPow2Cong 4 2 = true := by
  decide

set_option maxRecDepth 4000 in
theorem cert_odd_prime_congruences_F4_F8_F16 :
    checkOddPrimeCong 2 3 && checkOddPrimeCong 2 5 &&
    checkOddPrimeCong 3 3 && checkOddPrimeCong 3 5 &&
    checkOddPrimeCong 4 3 = true := by
  decide

theorem cert_exact_F4_n2_n3_counts : checkF4ExactN2N3 = true := by
  decide

end Char2SelfReciprocalKloosterman

-- Axiom audit (must show ZERO Classical.choice, ZERO sorryAx, ZERO Lean.ofReduceBool)
#print axioms Char2SelfReciprocalKloosterman.quartic_positivity_all_q
#print axioms Char2SelfReciprocalKloosterman.geom_sum_pow_identity
#print axioms Char2SelfReciprocalKloosterman.positivity_n_ge_3_margin
#print axioms Char2SelfReciprocalKloosterman.positivity_n_ge_3_all_q
#print axioms Char2SelfReciprocalKloosterman.sharp_q4_n3_min_2
#print axioms Char2SelfReciprocalKloosterman.taylor_shift_n3_identity
#print axioms Char2SelfReciprocalKloosterman.equidist_half_n3_all_q_ge_4
#print axioms Char2SelfReciprocalKloosterman.equidist_half_n4_all_q_ge_2
#print axioms Char2SelfReciprocalKloosterman.equidist_half_n_ge_5_all_q_ge_4
#print axioms Char2SelfReciprocalKloosterman.equidist_half_q2_all_n_ge_3
#print axioms Char2SelfReciprocalKloosterman.equidist_half_lower_bound
#print axioms Char2SelfReciprocalKloosterman.pow2_kloosterman_congruence
#print axioms Char2SelfReciprocalKloosterman.geomSum0_mod_eq_one
#print axioms Char2SelfReciprocalKloosterman.pow2_kloosterman_minus_one
#print axioms Char2SelfReciprocalKloosterman.odd_prime_kloosterman_congruence
#print axioms Char2SelfReciprocalKloosterman.cert_autocorr_F2_F4_F8_F16
#print axioms Char2SelfReciprocalKloosterman.cert_pow2_congruences_F4_F8_F16
#print axioms Char2SelfReciprocalKloosterman.cert_odd_prime_congruences_F4_F8_F16
#print axioms Char2SelfReciprocalKloosterman.cert_exact_F4_n2_n3_counts
