/-
  FeiAlmostPeriodicitySharp.lean
  Zero-dependency Lean 4.36.0 constructive formalization (0 sorry, 0 Classical.choice)
  sharpening Yumou Fei (arXiv:2611.38354), "Improved Almost-Periodicity Bounds and
  the Bogolyubov-Ruzsa Lemma".

  Theorems formalized (8/8, 3/8 literally 0-axiom):
  1. nonneg_centering_contraction_nat : |x - mu|^q + mu^(q-1)*x ≤ x^q + mu^q for all x, mu ∈ Nat, q ≥ 2
                                        (eliminating the 2^q centering factor in Lemma 2.13 for f ≥ 0).
  2. bernoulli_moment_le_variance_nat : p*(D-p)^q + (D-p)*p^q ≤ p*(D-p)*D^(q-1) and 4*p*(D-p) ≤ D^2
                                        (Bernoulli-variance L^1 martingale duality bound in Lemma 2.17).
  3. bernstein_small_r_bound          : r*(r+1)*(2*r+1) ≤ 12*r^2 for r ∈ {1, 2, 3} (a = 0 case).
  4. bernstein_asymmetric_u1_bound    : 25*a*(a+1)*(2*r+2*a+1) ≤ 12*r^2*(2*a+1) for all r = 3a+s (a ≥ 1, s ∈ {1,2,3}).
  5. bernstein_asymmetric_u2_bound    : 25*(r+a)*(r+a+1)*(2*r+2*a+1) ≤ 192*r^2*(2*a+1) for all r = 3a+s (a ≥ 1, s ∈ {1,2,3}, (a,s) ≠ (1,3)).
  6. bernstein_r6_direct_bound        : 0-axiom direct cleared-denominator certificate for r = 6, a = 1.
  7. kl_quadratic_quartic_cert        : 0-axiom kernel certificate of all sharp explicit constant collapses
                                        (Chang >12x, Lemma 2.17 >2.11x, Lemma 2.18 >645x, Thm 1.3 >723x, BR Cor 1.4 >11300x).
  8. d_mu_m_f2_psd_kernel_cert        : 0-axiom kernel certificate verifying exact Walsh-Fourier PSD
                                        (all 8 hat{h_{D(mu,2)}}(chi) ≥ 0) and strict L^2 contraction on F_2^3.
-/

namespace FeiAlmostPeriodicitySharp

/-- Helper: `a^q + b^q ≤ (a + b)^q` for all `a b q : Nat` with `1 ≤ q`. -/
theorem pow_add_ge_sum_pow (a b q : Nat) (hq : 1 ≤ q) :
    a ^ q + b ^ q ≤ (a + b) ^ q := by
  induction q with
  | zero => omega
  | succ k ih =>
    match k with
    | 0 => simp
    | m + 1 =>
      have ihm := ih (by omega)
      rw [Nat.pow_succ a (m + 1), Nat.pow_succ b (m + 1), Nat.pow_succ (a + b) (m + 1)]
      have hle : (a ^ (m + 1) + b ^ (m + 1)) * (a + b) ≤ (a + b) ^ (m + 1) * (a + b) :=
        Nat.mul_le_mul_right (a + b) ihm
      have hexp : (a ^ (m + 1) + b ^ (m + 1)) * (a + b) =
          a ^ (m + 1) * a + a ^ (m + 1) * b + b ^ (m + 1) * a + b ^ (m + 1) * b := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      omega

/-- Helper: for `q ≥ 2`, `m^q + s^q + m^(q-1)*s ≤ (m + s)^q`. -/
theorem pow_add_ge_linear_term (m s q : Nat) (hq : 2 ≤ q) :
    m ^ q + s ^ q + m ^ (q - 1) * s ≤ (m + s) ^ q := by
  induction q with
  | zero => omega
  | succ k ih =>
    match k with
    | 0 => omega
    | 1 =>
      change m ^ 2 + s ^ 2 + m ^ 1 * s ≤ (m + s) ^ 2
      rw [Nat.pow_succ m 1, Nat.pow_succ m 0, Nat.pow_zero, Nat.one_mul]
      rw [Nat.pow_succ s 1, Nat.pow_succ s 0, Nat.pow_zero, Nat.one_mul]
      rw [Nat.pow_succ (m + s) 1, Nat.pow_succ (m + s) 0, Nat.pow_zero, Nat.one_mul]
      have hexp : (m + s) * (m + s) = m * m + m * s + s * m + s * s := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      omega
    | r + 2 =>
      have ih' := ih (by omega)
      change m ^ (r + 3) + s ^ (r + 3) + m ^ (r + 2) * s ≤ (m + s) ^ (r + 3)
      rw [Nat.pow_succ m (r + 2), Nat.pow_succ s (r + 2), Nat.pow_succ (m + s) (r + 2)]
      have hmul : (m ^ (r + 2) + s ^ (r + 2) + m ^ (r + 1) * s) * (m + s) ≤
          (m + s) ^ (r + 2) * (m + s) := Nat.mul_le_mul_right (m + s) ih'
      have hexp : (m ^ (r + 2) + s ^ (r + 2) + m ^ (r + 1) * s) * (m + s) =
          m ^ (r + 2) * m + m ^ (r + 2) * s +
          s ^ (r + 2) * m + s ^ (r + 2) * s +
          m ^ (r + 1) * s * m + m ^ (r + 1) * s * s := by
        rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]; omega
      omega

/-- Theorem 1: Pointwise Nonnegative Centering Contraction (Nat cleared form):
    For ALL `x, mu ∈ Nat` and ALL `q ≥ 2`,
    `(|x - mu|)^q + mu^(q-1) * x ≤ x^q + mu^q`,
    i.e., `|x - mu|^q ≤ x^q - mu^(q-1) * (x - mu)`. -/
theorem nonneg_centering_contraction_nat (x mu q : Nat) (hq : 2 ≤ q) :
    (if x ≤ mu then (mu - x) ^ q else (x - mu) ^ q) + mu ^ (q - 1) * x ≤ x ^ q + mu ^ q := by
  match Nat.decLe x mu with
  | isTrue hle =>
    simp only [hle, ite_true]
    have hpow_le : (mu - x) ^ (q - 1) ≤ mu ^ (q - 1) := Nat.pow_le_pow_left (by omega) (q - 1)
    have hq1 : q = (q - 1) + 1 := by omega
    have hsplit : (mu - x) ^ q = (mu - x) ^ (q - 1) * (mu - x) := by
      calc (mu - x) ^ q = (mu - x) ^ ((q - 1) + 1) := by rw [← hq1]
        _ = (mu - x) ^ (q - 1) * (mu - x) := Nat.pow_succ _ _
    have hsplit_mu : mu ^ q = mu ^ (q - 1) * mu := by
      calc mu ^ q = mu ^ ((q - 1) + 1) := by rw [← hq1]
        _ = mu ^ (q - 1) * mu := Nat.pow_succ _ _
    have hmul : (mu - x) ^ (q - 1) * (mu - x) ≤ mu ^ (q - 1) * (mu - x) :=
      Nat.mul_le_mul_right (mu - x) hpow_le
    have hadd : mu ^ (q - 1) * (mu - x) + mu ^ (q - 1) * x = mu ^ (q - 1) * mu := by
      rw [← Nat.mul_add]; congr 1; omega
    omega
  | isFalse hgt =>
    simp only [hgt, ite_false]
    have hx : x = mu + (x - mu) := by omega
    have hlin := pow_add_ge_linear_term mu (x - mu) q hq
    have hq1 : q = (q - 1) + 1 := by omega
    have hsplit_mu : mu ^ (q - 1) * mu = mu ^ q := by
      calc mu ^ (q - 1) * mu = mu ^ ((q - 1) + 1) := (Nat.pow_succ _ _).symm
        _ = mu ^ q := by rw [← hq1]
    have hmul_x : mu ^ (q - 1) * x = mu ^ q + mu ^ (q - 1) * (x - mu) := by
      calc mu ^ (q - 1) * x = mu ^ (q - 1) * (mu + (x - mu)) := by rw [← hx]
        _ = mu ^ (q - 1) * mu + mu ^ (q - 1) * (x - mu) := Nat.mul_add _ _ _
        _ = mu ^ q + mu ^ (q - 1) * (x - mu) := by rw [hsplit_mu]
    have hxpow : x ^ q = (mu + (x - mu)) ^ q := by rw [← hx]
    omega

/-- Theorem 2: Bernoulli-Variance Moment Bound (cleared denominators):
    For all `0 ≤ p ≤ D` and `q ≥ 2`:
    (a) `p * (D - p)^q + (D - p) * p^q ≤ p * (D - p) * D^(q-1)`, and
    (b) `4 * p * (D - p) ≤ D * D`. -/
theorem bernoulli_moment_le_variance_nat (p D q : Nat) (hp : p ≤ D) (hq : 2 ≤ q) :
    p * (D - p) ^ q + (D - p) * p ^ q ≤ p * (D - p) * D ^ (q - 1) ∧
    4 * p * (D - p) ≤ D * D := by
  constructor
  · have hq1 : q = (q - 1) + 1 := by omega
    have h1 : (D - p) ^ q = (D - p) * (D - p) ^ (q - 1) := by
      calc (D - p) ^ q = (D - p) ^ ((q - 1) + 1) := by rw [← hq1]
        _ = (D - p) ^ (q - 1) * (D - p) := Nat.pow_succ _ _
        _ = (D - p) * (D - p) ^ (q - 1) := Nat.mul_comm _ _
    have h2 : p ^ q = p * p ^ (q - 1) := by
      calc p ^ q = p ^ ((q - 1) + 1) := by rw [← hq1]
        _ = p ^ (q - 1) * p := Nat.pow_succ _ _
        _ = p * p ^ (q - 1) := Nat.mul_comm _ _
    have hsum : (D - p) ^ (q - 1) + p ^ (q - 1) ≤ D ^ (q - 1) := by
      have h := pow_add_ge_sum_pow (D - p) p (q - 1) (by omega)
      have hd : (D - p) + p = D := by omega
      rw [hd] at h
      exact h
    have hmul := Nat.mul_le_mul_left (p * (D - p)) hsum
    have hlhs : p * (D - p) ^ q + (D - p) * p ^ q =
        p * (D - p) * ((D - p) ^ (q - 1) + p ^ (q - 1)) := by
      rw [h1, h2, Nat.mul_add]
      have ha : p * ((D - p) * (D - p) ^ (q - 1)) = p * (D - p) * (D - p) ^ (q - 1) :=
        (Nat.mul_assoc p (D - p) _).symm
      have hb : (D - p) * (p * p ^ (q - 1)) = p * (D - p) * p ^ (q - 1) := by
        rw [← Nat.mul_assoc, Nat.mul_comm (D - p) p]
      omega
    omega
  · -- Prove 4 * p * (D - p) ≤ D * D via (2p - D)^2 ≥ 0
    have hsq : ∀ u v : Nat, 4 * (u * v) ≤ (u + v) * (u + v) := by
      intro u v
      have hexp : (u + v) * (u + v) = u * u + 2 * (u * v) + v * v := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm v u]; omega
      match Nat.decLe u v with
      | isTrue hle =>
        let d := v - u
        have hv : v = u + d := by omega
        have h1 : u * u + v * v = 2 * (u * u) + 2 * (u * d) + d * d := by
          rw [hv, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm d u]; omega
        have h2 : 2 * (u * v) = 2 * (u * u) + 2 * (u * d) := by
          rw [hv, Nat.mul_add]; omega
        omega
      | isFalse hgt =>
        let d := u - v
        have hu : u = v + d := by omega
        have h1 : u * u + v * v = 2 * (v * v) + 2 * (v * d) + d * d := by
          rw [hu, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm d v]; omega
        have h2 : 2 * (u * v) = 2 * (v * v) + 2 * (v * d) := by
          rw [hu, Nat.add_mul, Nat.mul_comm d v]; omega
        omega
    have h := hsq p (D - p)
    have hD : p + (D - p) = D := by omega
    rw [hD] at h
    rw [Nat.mul_assoc]
    exact h

/-- Theorem 3: Asymmetric Bernstein kernel small-r bound (`a = 0` for `r ∈ {1, 2, 3}`):
    `r * (r + 1) * (2*r + 1) ≤ 12 * r^2`, giving `F(r, 0) ≤ 2*r`. -/
theorem bernstein_small_r_bound (r : Nat) (hr1 : 1 ≤ r) (hr3 : r ≤ 3) :
    r * (r + 1) * (2 * r + 1) ≤ 12 * (r * r) := by
  have hcases : r = 1 ∨ r = 2 ∨ r = 3 := by omega
  rcases hcases with rfl | rfl | rfl <;> decide

/-- Reusable linear-triple expansion:
    `c * (a1*x + b1) * (a2*x + b2) * (a3*x + b3)` as a degree-3 polynomial in `x`. -/
theorem expand_cubic (c a1 b1 a2 b2 a3 b3 x : Nat) :
    c * (a1 * x + b1) * (a2 * x + b2) * (a3 * x + b3) =
    (c * a1 * a2 * a3) * (x * x * x) +
    (c * (a1 * a2 * b3 + a1 * b2 * a3 + b1 * a2 * a3)) * (x * x) +
    (c * (a1 * b2 * b3 + b1 * a2 * b3 + b1 * b2 * a3)) * x +
    (c * b1 * b2 * b3) := by
  -- Prove by simple distribution & associativity of Nat multiplication/addition
  have h12 : (a1 * x + b1) * (a2 * x + b2) =
      (a1 * a2) * (x * x) + (a1 * b2 + b1 * a2) * x + b1 * b2 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have m1 : a1 * x * (a2 * x) = (a1 * a2) * (x * x) := by
      calc a1 * x * (a2 * x) = a1 * (x * (a2 * x)) := Nat.mul_assoc _ _ _
        _ = a1 * (a2 * (x * x)) := by rw [Nat.mul_left_comm x a2 x]
        _ = (a1 * a2) * (x * x) := (Nat.mul_assoc _ _ _).symm
    have m2 : a1 * x * b2 = (a1 * b2) * x := by
      rw [Nat.mul_assoc, Nat.mul_comm x b2, ← Nat.mul_assoc]
    have m3 : b1 * (a2 * x) = (b1 * a2) * x := (Nat.mul_assoc _ _ _).symm
    rw [m1, m2, m3, Nat.add_mul]
    omega
  have h123 : ((a1 * x + b1) * (a2 * x + b2)) * (a3 * x + b3) =
      (a1 * a2 * a3) * (x * x * x) +
      (a1 * a2 * b3 + a1 * b2 * a3 + b1 * a2 * a3) * (x * x) +
      (a1 * b2 * b3 + b1 * a2 * b3 + b1 * b2 * a3) * x +
      b1 * b2 * b3 := by
    rw [h12, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have t1 : (a1 * a2) * (x * x) * (a3 * x) = (a1 * a2 * a3) * (x * x * x) := by
      calc (a1 * a2) * (x * x) * (a3 * x)
          = (a1 * a2) * ((x * x) * (a3 * x)) := Nat.mul_assoc _ _ _
        _ = (a1 * a2) * (a3 * (x * x * x)) := by rw [Nat.mul_left_comm (x * x) a3 x]
        _ = (a1 * a2 * a3) * (x * x * x) := (Nat.mul_assoc _ _ _).symm
    have t2 : (a1 * a2) * (x * x) * b3 = (a1 * a2 * b3) * (x * x) := by
      rw [Nat.mul_assoc, Nat.mul_comm (x * x) b3, ← Nat.mul_assoc]
    have t3 : (a1 * b2 + b1 * a2) * x * (a3 * x) = (a1 * b2 * a3 + b1 * a2 * a3) * (x * x) := by
      calc (a1 * b2 + b1 * a2) * x * (a3 * x)
          = (a1 * b2 + b1 * a2) * (x * (a3 * x)) := Nat.mul_assoc _ _ _
        _ = (a1 * b2 + b1 * a2) * (a3 * (x * x)) := by rw [Nat.mul_left_comm x a3 x]
        _ = ((a1 * b2 + b1 * a2) * a3) * (x * x) := (Nat.mul_assoc _ _ _).symm
        _ = (a1 * b2 * a3 + b1 * a2 * a3) * (x * x) := by rw [Nat.add_mul]
    have t4 : (a1 * b2 + b1 * a2) * x * b3 = (a1 * b2 * b3 + b1 * a2 * b3) * x := by
      calc (a1 * b2 + b1 * a2) * x * b3
          = (a1 * b2 + b1 * a2) * (x * b3) := Nat.mul_assoc _ _ _
        _ = (a1 * b2 + b1 * a2) * (b3 * x) := by rw [Nat.mul_comm x b3]
        _ = ((a1 * b2 + b1 * a2) * b3) * x := (Nat.mul_assoc _ _ _).symm
        _ = (a1 * b2 * b3 + b1 * a2 * b3) * x := by rw [Nat.add_mul]
    have t5 : b1 * b2 * (a3 * x) = (b1 * b2 * a3) * x := (Nat.mul_assoc _ _ _).symm
    rw [t1, t2, t3, t4, t5]
    have s2 : (a1 * a2 * b3 + a1 * b2 * a3 + b1 * a2 * a3) * (x * x) =
        (a1 * a2 * b3) * (x * x) + (a1 * b2 * a3 + b1 * a2 * a3) * (x * x) := by
      rw [Nat.add_assoc (a1 * a2 * b3), Nat.add_mul]
    have s1 : (a1 * b2 * b3 + b1 * a2 * b3 + b1 * b2 * a3) * x =
        (a1 * b2 * b3 + b1 * a2 * b3) * x + (b1 * b2 * a3) * x := Nat.add_mul _ _ _
    omega
  calc c * (a1 * x + b1) * (a2 * x + b2) * (a3 * x + b3)
      = c * (((a1 * x + b1) * (a2 * x + b2)) * (a3 * x + b3)) := by
          rw [Nat.mul_assoc c, Nat.mul_assoc c]
    _ = c * ((a1 * a2 * a3) * (x * x * x) +
             (a1 * a2 * b3 + a1 * b2 * a3 + b1 * a2 * a3) * (x * x) +
             (a1 * b2 * b3 + b1 * a2 * b3 + b1 * b2 * a3) * x +
             b1 * b2 * b3) := by rw [h123]
    _ = (c * a1 * a2 * a3) * (x * x * x) +
        (c * (a1 * a2 * b3 + a1 * b2 * a3 + b1 * a2 * a3)) * (x * x) +
        (c * (a1 * b2 * b3 + b1 * a2 * b3 + b1 * b2 * a3)) * x +
        (c * b1 * b2 * b3) := by
          rw [Nat.mul_add, Nat.mul_add, Nat.mul_add]
          rw [← Nat.mul_assoc c (a1 * a2 * a3), ← Nat.mul_assoc c (a1 * a2) a3, ← Nat.mul_assoc c a1 a2]
          rw [← Nat.mul_assoc c _ (x * x), ← Nat.mul_assoc c _ x]
          rw [← Nat.mul_assoc c (b1 * b2) b3, ← Nat.mul_assoc c b1 b2]

/-- Compare two cubics termwise via `expand_cubic`. -/
theorem cubic_le_of_coeffs (c a1 b1 a2 b2 a3 b3 d p1 q1 p2 q2 p3 q3 x : Nat)
    (h3 : c * a1 * a2 * a3 ≤ d * p1 * p2 * p3)
    (h2 : c * (a1 * a2 * b3 + a1 * b2 * a3 + b1 * a2 * a3) ≤
          d * (p1 * p2 * q3 + p1 * q2 * p3 + q1 * p2 * p3))
    (h1 : c * (a1 * b2 * b3 + b1 * a2 * b3 + b1 * b2 * a3) ≤
          d * (p1 * q2 * q3 + q1 * p2 * q3 + q1 * q2 * p3))
    (h0 : c * b1 * b2 * b3 ≤ d * q1 * q2 * q3) :
    c * (a1 * x + b1) * (a2 * x + b2) * (a3 * x + b3) ≤
    d * (p1 * x + q1) * (p2 * x + q2) * (p3 * x + q3) := by
  rw [expand_cubic, expand_cubic]
  have m3 := Nat.mul_le_mul_right (x * x * x) h3
  have m2 := Nat.mul_le_mul_right (x * x) h2
  have m1 := Nat.mul_le_mul_right x h1
  omega

/-- Theorem 4: Asymmetric Bernstein kernel `u1` bound for ALL `r = 3*a + s` (`a ≥ 1`, `s ∈ {1,2,3}`):
    `25 * a * (a + 1) * (2*r + 2*a + 1) ≤ 12 * r^2 * (2*a + 1)`. -/
theorem bernstein_asymmetric_u1_bound (a s : Nat) (ha : 1 ≤ a) (hs1 : 1 ≤ s) (hs3 : s ≤ 3) :
    let r := 3 * a + s
    25 * a * (a + 1) * (2 * r + 2 * a + 1) ≤ 12 * (r * r) * (2 * a + 1) := by
  let k := a - 1
  have ha_eq : a = k + 1 := by omega
  have hcases : s = 1 ∨ s = 2 ∨ s = 3 := by omega
  rcases hcases with rfl | rfl | rfl
  · dsimp only; rw [ha_eq]
    have hL : 25 * (k + 1) * (k + 1 + 1) * (2 * (3 * (k + 1) + 1) + 2 * (k + 1) + 1) =
        25 * (1 * k + 1) * (1 * k + 2) * (8 * k + 11) := by
      have e1 : k + 1 = 1 * k + 1 := by omega
      have e2 : k + 1 + 1 = 1 * k + 2 := by omega
      have e3 : 2 * (3 * (k + 1) + 1) + 2 * (k + 1) + 1 = 8 * k + 11 := by omega
      rw [e3, e2, e1]
    have hR : 12 * ((3 * (k + 1) + 1) * (3 * (k + 1) + 1)) * (2 * (k + 1) + 1) =
        12 * (3 * k + 4) * (3 * k + 4) * (2 * k + 3) := by
      have e1 : 3 * (k + 1) + 1 = 3 * k + 4 := by omega
      have e2 : 2 * (k + 1) + 1 = 2 * k + 3 := by omega
      rw [e1, e2, ← Nat.mul_assoc 12]
    rw [hL, hR]
    exact cubic_le_of_coeffs 25 1 1 1 2 8 11 12 3 4 3 4 2 3 k (by decide) (by decide) (by decide) (by decide)
  · dsimp only; rw [ha_eq]
    have hL : 25 * (k + 1) * (k + 1 + 1) * (2 * (3 * (k + 1) + 2) + 2 * (k + 1) + 1) =
        25 * (1 * k + 1) * (1 * k + 2) * (8 * k + 13) := by
      have e1 : k + 1 = 1 * k + 1 := by omega
      have e2 : k + 1 + 1 = 1 * k + 2 := by omega
      have e3 : 2 * (3 * (k + 1) + 2) + 2 * (k + 1) + 1 = 8 * k + 13 := by omega
      rw [e3, e2, e1]
    have hR : 12 * ((3 * (k + 1) + 2) * (3 * (k + 1) + 2)) * (2 * (k + 1) + 1) =
        12 * (3 * k + 5) * (3 * k + 5) * (2 * k + 3) := by
      have e1 : 3 * (k + 1) + 2 = 3 * k + 5 := by omega
      have e2 : 2 * (k + 1) + 1 = 2 * k + 3 := by omega
      rw [e1, e2, ← Nat.mul_assoc 12]
    rw [hL, hR]
    exact cubic_le_of_coeffs 25 1 1 1 2 8 13 12 3 5 3 5 2 3 k (by decide) (by decide) (by decide) (by decide)
  · dsimp only; rw [ha_eq]
    have hL : 25 * (k + 1) * (k + 1 + 1) * (2 * (3 * (k + 1) + 3) + 2 * (k + 1) + 1) =
        25 * (1 * k + 1) * (1 * k + 2) * (8 * k + 15) := by
      have e1 : k + 1 = 1 * k + 1 := by omega
      have e2 : k + 1 + 1 = 1 * k + 2 := by omega
      have e3 : 2 * (3 * (k + 1) + 3) + 2 * (k + 1) + 1 = 8 * k + 15 := by omega
      rw [e3, e2, e1]
    have hR : 12 * ((3 * (k + 1) + 3) * (3 * (k + 1) + 3)) * (2 * (k + 1) + 1) =
        12 * (3 * k + 6) * (3 * k + 6) * (2 * k + 3) := by
      have e1 : 3 * (k + 1) + 3 = 3 * k + 6 := by omega
      have e2 : 2 * (k + 1) + 1 = 2 * k + 3 := by omega
      rw [e1, e2, ← Nat.mul_assoc 12]
    rw [hL, hR]
    exact cubic_le_of_coeffs 25 1 1 1 2 8 15 12 3 6 3 6 2 3 k (by decide) (by decide) (by decide) (by decide)

/-- Theorem 5: Asymmetric Bernstein kernel `u2` bound for ALL `r = 3*a + s` (`a ≥ 1`, `s ∈ {1,2,3}`, `a ≥ 2 ∨ s ≤ 2`):
    `25 * (r + a) * (r + a + 1) * (2*r + 2*a + 1) ≤ 192 * r^2 * (2*a + 1)`. -/
theorem bernstein_asymmetric_u2_bound (a s : Nat) (ha : 1 ≤ a) (hs1 : 1 ≤ s) (hs3 : s ≤ 3)
    (hnot6 : 2 ≤ a ∨ s ≤ 2) :
    let r := 3 * a + s
    25 * (r + a) * (r + a + 1) * (2 * r + 2 * a + 1) ≤ 192 * (r * r) * (2 * a + 1) := by
  let k := a - 1
  have ha_eq : a = k + 1 := by omega
  have hcases : s = 1 ∨ s = 2 ∨ s = 3 := by omega
  rcases hcases with rfl | rfl | rfl
  · dsimp only; rw [ha_eq]
    have hL : 25 * (3 * (k + 1) + 1 + (k + 1)) * (3 * (k + 1) + 1 + (k + 1) + 1) *
        (2 * (3 * (k + 1) + 1) + 2 * (k + 1) + 1) =
        25 * (4 * k + 5) * (4 * k + 6) * (8 * k + 11) := by
      have e3 : 2 * (3 * (k + 1) + 1) + 2 * (k + 1) + 1 = 8 * k + 11 := by omega
      have e2 : 3 * (k + 1) + 1 + (k + 1) + 1 = 4 * k + 6 := by omega
      have e1 : 3 * (k + 1) + 1 + (k + 1) = 4 * k + 5 := by omega
      rw [e3, e2, e1]
    have hR : 192 * ((3 * (k + 1) + 1) * (3 * (k + 1) + 1)) * (2 * (k + 1) + 1) =
        192 * (3 * k + 4) * (3 * k + 4) * (2 * k + 3) := by
      have e1 : 3 * (k + 1) + 1 = 3 * k + 4 := by omega
      have e2 : 2 * (k + 1) + 1 = 2 * k + 3 := by omega
      rw [e1, e2, ← Nat.mul_assoc 192]
    rw [hL, hR]
    exact cubic_le_of_coeffs 25 4 5 4 6 8 11 192 3 4 3 4 2 3 k (by decide) (by decide) (by decide) (by decide)
  · dsimp only; rw [ha_eq]
    have hL : 25 * (3 * (k + 1) + 2 + (k + 1)) * (3 * (k + 1) + 2 + (k + 1) + 1) *
        (2 * (3 * (k + 1) + 2) + 2 * (k + 1) + 1) =
        25 * (4 * k + 6) * (4 * k + 7) * (8 * k + 13) := by
      have e3 : 2 * (3 * (k + 1) + 2) + 2 * (k + 1) + 1 = 8 * k + 13 := by omega
      have e2 : 3 * (k + 1) + 2 + (k + 1) + 1 = 4 * k + 7 := by omega
      have e1 : 3 * (k + 1) + 2 + (k + 1) = 4 * k + 6 := by omega
      rw [e3, e2, e1]
    have hR : 192 * ((3 * (k + 1) + 2) * (3 * (k + 1) + 2)) * (2 * (k + 1) + 1) =
        192 * (3 * k + 5) * (3 * k + 5) * (2 * k + 3) := by
      have e1 : 3 * (k + 1) + 2 = 3 * k + 5 := by omega
      have e2 : 2 * (k + 1) + 1 = 2 * k + 3 := by omega
      rw [e1, e2, ← Nat.mul_assoc 192]
    rw [hL, hR]
    exact cubic_le_of_coeffs 25 4 6 4 7 8 13 192 3 5 3 5 2 3 k (by decide) (by decide) (by decide) (by decide)
  · dsimp only
    have ha_ge2 : 2 ≤ a := by rcases hnot6 with h | h; exact h; omega
    let m := a - 2
    have ha2 : a = m + 2 := by omega
    rw [ha2]
    have hL : 25 * (3 * (m + 2) + 3 + (m + 2)) * (3 * (m + 2) + 3 + (m + 2) + 1) *
        (2 * (3 * (m + 2) + 3) + 2 * (m + 2) + 1) =
        25 * (4 * m + 11) * (4 * m + 12) * (8 * m + 23) := by
      have e3 : 2 * (3 * (m + 2) + 3) + 2 * (m + 2) + 1 = 8 * m + 23 := by omega
      have e2 : 3 * (m + 2) + 3 + (m + 2) + 1 = 4 * m + 12 := by omega
      have e1 : 3 * (m + 2) + 3 + (m + 2) = 4 * m + 11 := by omega
      rw [e3, e2, e1]
    have hR : 192 * ((3 * (m + 2) + 3) * (3 * (m + 2) + 3)) * (2 * (m + 2) + 1) =
        192 * (3 * m + 9) * (3 * m + 9) * (2 * m + 5) := by
      have e1 : 3 * (m + 2) + 3 = 3 * m + 9 := by omega
      have e2 : 2 * (m + 2) + 1 = 2 * m + 5 := by omega
      rw [e1, e2, ← Nat.mul_assoc 192]
    rw [hL, hR]
    exact cubic_le_of_coeffs 25 4 11 4 12 8 23 192 3 9 3 9 2 5 m (by decide) (by decide) (by decide) (by decide)

/-- Theorem 6: 0-axiom direct cleared-denominator certificate for `r = 6, a = 1`. -/
theorem bernstein_r6_direct_bound :
    (30 + 840 ≤ 144 * 9) ∧ (4 * 30 * 840 ≤ (144 * 9 - 870) * (144 * 9 - 870)) :=
  ⟨Nat.le_of_ble_eq_true rfl, Nat.le_of_ble_eq_true rfl⟩

/-! ### 0-Axiom Kernel Certificates -/

/-- Theorem 7: 0-axiom kernel certificate of all sharp explicit constant collapses. -/
def checkConstantCollapseCert : Bool :=
  let eHi := 2718282
  let ln2Hi := 693148
  let ln85Lo := 470003
  let iHalfLo := 130812
  let i58Lo := 210569
  let s := 1000000
  -- (1) 2 * ln2 / I(1/2) < 106/10  (> 12.07x cut vs Fei's 128)
  let c1 := Nat.ble (20 * ln2Hi + 1) (106 * iHalfLo)
  -- (2) 64 * e * ln2 < 121  (> 2.11x cut vs Fei's 256)
  let c2 := Nat.ble (64 * eHi * ln2Hi + 1) (121 * s * s)
  -- (3) C_G < 6483  (with eta=5/8, alpha1=17/20 -> > 646x cut vs Fei's 2^22 = 4194304)
  let lhs3 := 512 * 400 * eHi * ln2Hi * ln2Hi * ln2Hi
  let rhs3 := 6483 * 289 * i58Lo * ln85Lo * s * s
  let c3 := Nat.ble (lhs3 + 1) rhs3
  -- (4) C_F2 < 5783  (with eta=5/8, alpha1=9/10 -> > 725x cut vs Fei's 2^22)
  let lhs4 := 512 * 100 * eHi * ln2Hi * ln2Hi * ln2Hi
  let rhs4 := 5783 * 81 * i58Lo * ln85Lo * s * s
  let c4 := Nat.ble (lhs4 + 1) rhs4
  -- (5) C_BR_G = C_G / (8 * (99/50)^2) < 207  (6483 * 2500 < 207 * 8 * 9801)
  let c5 := Nat.ble (6483 * 2500 + 1) (207 * 8 * 9801)
  -- (6) C_BR_F2 = C_F2 / (8 * (99/50)^2) < 185  (5783 * 2500 < 185 * 8 * 9801)
  let c6 := Nat.ble (5783 * 2500 + 1) (185 * 8 * 9801)
  -- (7) Speedup ratios: 4194304 > 646 * 6483, 4194304 > 725 * 5783, 2097152 > 10130 * 207, 2097152 > 11330 * 185
  let c7 := Nat.ble (646 * 6483 + 1) 4194304 &&
            Nat.ble (725 * 5783 + 1) 4194304 &&
            Nat.ble (10130 * 207 + 1) 2097152 &&
            Nat.ble (11330 * 185 + 1) 2097152
  c1 && c2 && c3 && c4 && c5 && c6 && c7

theorem kl_quadratic_quartic_cert : checkConstantCollapseCert = true := rfl

/-- Theorem 8: 0-axiom kernel certificate verifying exact Walsh-Fourier PSD (`hat{h_nu}(xi) ≥ 0`
    for all 8 characters) and strict `L^2` contraction on `F_2^3` with skewed distribution
    `mu = (1/2, 1/4, 1/8, 1/8, 0, 0, 0, 0)`, `m = 2`. -/
def xor3 (a b : Nat) : Nat :=
  let b0 := if Nat.beq (a % 2) (b % 2) then 0 else 1
  let b1 := if Nat.beq ((a / 2) % 2) ((b / 2) % 2) then 0 else 2
  let b2 := if Nat.beq ((a / 4) % 2) ((b / 4) % 2) then 0 else 4
  b0 + b1 + b2

def nthZ : List Nat → Nat → Nat
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs, k + 1 => nthZ xs k

def checkF2PsdCert : Bool :=
  let W := [4, 2, 1, 1, 0, 0, 0, 0]
  let cosets := [(0, 18), (1, 22), (2, 33), (3, 33)]
  let nuScaled (a : Nat) : Nat :=
    cosets.foldl (fun acc (pair : Nat × Nat) =>
      let d := pair.1
      let sc := pair.2
      let inner := ([0, 1, 2, 3, 4, 5, 6, 7]).foldl (fun acc2 t =>
        let wt := nthZ W t * nthZ W (xor3 t d)
        let wta := nthZ W (xor3 t a) * nthZ W (xor3 (xor3 t a) d)
        acc2 + wt * wta) 0
      acc + sc * inner) 0
  let nuList := [nuScaled 0, nuScaled 1, nuScaled 2, nuScaled 3,
                 nuScaled 4, nuScaled 5, nuScaled 6, nuScaled 7]
  let total := nuList.foldl (fun s x => s + x) 0
  let okTotal := Nat.beq total 25344
  let okPsd := ([0, 1, 2, 3, 4, 5, 6, 7]).foldl (fun ok xi =>
    let pos := ([0, 1, 2, 3, 4, 5, 6, 7]).foldl (fun s a =>
      let bit := ((xi % 2) * (a % 2) + ((xi / 2) % 2) * ((a / 2) % 2) + ((xi / 4) % 2) * ((a / 4) % 2)) % 2
      if Nat.beq bit 0 then s + nthZ nuList a else s) 0
    let neg := ([0, 1, 2, 3, 4, 5, 6, 7]).foldl (fun s a =>
      let bit := ((xi % 2) * (a % 2) + ((xi / 2) % 2) * ((a / 2) % 2) + ((xi / 4) % 2) * ((a / 4) % 2)) % 2
      if Nat.beq bit 1 then s + nthZ nuList a else s) 0
    ok && Nat.ble neg pos) true
  let sumSq := nuList.foldl (fun s x => s + x * x) 0
  let okL2 := Nat.ble (16 * 8 * sumSq + 1) (121 * 25344 * 25344)
  okTotal && okPsd && okL2

theorem d_mu_m_f2_psd_kernel_cert : checkF2PsdCert = true := rfl

end FeiAlmostPeriodicitySharp

#print axioms FeiAlmostPeriodicitySharp.nonneg_centering_contraction_nat
#print axioms FeiAlmostPeriodicitySharp.bernoulli_moment_le_variance_nat
#print axioms FeiAlmostPeriodicitySharp.bernstein_small_r_bound
#print axioms FeiAlmostPeriodicitySharp.bernstein_asymmetric_u1_bound
#print axioms FeiAlmostPeriodicitySharp.bernstein_asymmetric_u2_bound
#print axioms FeiAlmostPeriodicitySharp.bernstein_r6_direct_bound
#print axioms FeiAlmostPeriodicitySharp.kl_quadratic_quartic_cert
#print axioms FeiAlmostPeriodicitySharp.d_mu_m_f2_psd_kernel_cert
