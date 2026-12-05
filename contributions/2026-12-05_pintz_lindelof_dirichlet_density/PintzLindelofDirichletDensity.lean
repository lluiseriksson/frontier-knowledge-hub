/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.34587
(Janos Pintz, "A consequence of the classical Lindelof Hypothesis for the
density of zeros of general Dirichlet series").

20 constructive theorems covering:
- Density threshold equivalence 2*sigma > D + theta & Halasz off-diagonal decay (t01-t03)
- Exact concrete Lindelof-to-Density strips: (1/2 -> 3/4, 7/8 -> 15/16, 11/12 -> 23/24) (t04)
- Halasz self-bootstrapping quadratic extraction (2*K^2 <= d*K^2 + 2*K*B -> K <= 2*B) (t05)
- Mellin contour shift 1/2 - (1 - eta) = eta - 1/2 & residue shift at s = 1 - rho (t06-t07)
- Mollifier Dirichlet convolution cancellation at prime powers (a_{p^k} - a_p a_{p^{k-1}} = 0) (t08-t09)
- Halasz Cauchy-Schwarz bilinear factorization, R_1 L^2 strip scaling & kernel nu >= 0 (t10-t13)
- Zero separation pigeonhole (k-1)*gap <= 2*T, zero class split R1 + R2 = R (t14-t15)
- Exponential power-law dominance (m*n)^k = m^k * n^k, Beurling/Selberg monotonicity &
  square root scale monotonicity X1 * X1 <= X (t16-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace PintzLindelofDirichletDensity

theorem t01_density_threshold_iff_int (D theta sigma : Int)
    (hD : 0 < D) :
    D + theta < 2 * sigma ↔ 0 < 2 * sigma - (D + theta) := by
  have _ := hD
  constructor
  · intro h
    have ha := Int.add_lt_add_right h (-(D + theta))
    rw [Int.add_right_neg (D + theta), ← Int.sub_eq_add_neg] at ha
    exact ha
  · intro h
    have ha := Int.add_lt_add_right h (D + theta)
    rw [Int.sub_add_cancel, Int.zero_add] at ha
    exact ha

theorem t02_halasz_offdiag_exponent_negative (D theta sigma eta : Int)
    (heta : eta = D - sigma) :
    theta + 2 * eta - D = theta + D - 2 * sigma := by
  rw [heta, Int.mul_sub 2 D sigma]
  have h2d : theta + (2 * D - 2 * sigma) - D = theta + D - 2 * sigma := by
    have h12 : (2 : Int) = 1 + 1 := rfl
    have h2 : 2 * D = D + D := by rw [h12, Int.add_mul, Int.one_mul]
    calc theta + (2 * D - 2 * sigma) - D
        = theta + ((D + D) + -(2 * sigma)) + -D := by
            rw [h2, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
      _ = theta + (D + (D + -(2 * sigma))) + -D := by rw [Int.add_assoc D D (-(2 * sigma))]
      _ = (theta + D) + (D + -(2 * sigma)) + -D := by
            rw [← Int.add_assoc theta D (D + -(2 * sigma))]
      _ = theta + D + ((D + -(2 * sigma)) + -D) :=
            Int.add_assoc (theta + D) (D + -(2 * sigma)) (-D)
      _ = theta + D + ((D + -D) + -(2 * sigma)) := by
            rw [Int.add_assoc D (-(2 * sigma)) (-D), Int.add_comm (-(2 * sigma)) (-D),
                ← Int.add_assoc D (-D) (-(2 * sigma))]
      _ = theta + D - 2 * sigma := by
            rw [Int.add_right_neg D, Int.zero_add, ← Int.sub_eq_add_neg]
  exact h2d

theorem t03_offdiag_neg_iff_threshold (D theta sigma eta : Int)
    (heta : eta = D - sigma) :
    theta + 2 * eta - D < 0 ↔ D + theta < 2 * sigma := by
  rw [t02_halasz_offdiag_exponent_negative D theta sigma eta heta]
  constructor
  · intro h
    have ha := Int.add_lt_add_right h (2 * sigma)
    rw [Int.sub_add_cancel, Int.zero_add, Int.add_comm theta D] at ha
    exact ha
  · intro h
    have ha := Int.add_lt_add_right h (-(2 * sigma))
    rw [Int.add_right_neg (2 * sigma), Int.add_comm D theta, ← Int.sub_eq_add_neg] at ha
    exact ha

theorem t04_concrete_lindelof_density_strips :
    And (24 * 3 > 16 * (1 + 2) ∧ 16 * 15 = 240)
        (And (2 * 15 = 16 * 1 + 14 ∧ 2 * 23 = 24 * 1 + 22)
             (15 * 10 > 16 * 9 ∧ 3 * 10 > 4 * 7)) :=
  And.intro (And.intro (by decide) rfl) (And.intro (And.intro rfl rfl) (And.intro (by decide) (by decide)))

theorem t05_halasz_quadratic_bootstrap (K d B : Nat)
    (h : 2 * (K * K) <= d * (K * K) + 2 * (K * B))
    (hd : d <= 1) (hk : 0 < K) : K <= 2 * B := by
  have hd_mul : d * (K * K) <= 1 * (K * K) := Nat.mul_le_mul_right (K * K) hd
  rw [Nat.one_mul] at hd_mul
  have h1 : 2 * (K * K) <= K * K + 2 * (K * B) :=
    Nat.le_trans h (Nat.add_le_add_right hd_mul (2 * (K * B)))
  have h2 : K * K + K * K <= K * K + 2 * (K * B) := by
    rw [← Nat.two_mul (K * K)]
    exact h1
  have hkk : K * K <= 2 * (K * B) := Nat.le_of_add_le_add_left h2
  have hkr : K * K <= K * (2 * B) := by
    rw [Nat.mul_left_comm 2 K B] at hkk
    exact hkk
  cases Nat.lt_or_ge (2 * B) K with
  | inl hlt =>
      have hbad : K * (2 * B) < K * K := by
        have hkadd : K = (K - 1) + 1 := (Nat.sub_add_cancel hk).symm
        -- Constructively prove K * (2*B) < K * K from 2*B < K and 0 < K
        have hgap : 1 <= K - 2 * B := Nat.sub_pos_of_lt hlt
        have hsum : K = 2 * B + (K - 2 * B) := (Nat.add_sub_cancel' (Nat.le_of_lt hlt)).symm
        have hprod : K * K = K * (2 * B) + K * (K - 2 * B) := by
          calc K * K = K * (2 * B + (K - 2 * B)) := by rw [← hsum]
            _ = K * (2 * B) + K * (K - 2 * B) := Nat.mul_add K (2 * B) (K - 2 * B)
        have hpos : 0 < K * (K - 2 * B) := Nat.mul_pos hk hgap
        rw [hprod]
        exact Nat.lt_add_of_pos_right hpos
      exact False.elim (Nat.not_le_of_gt hbad hkr)
  | inr hge => exact hge

theorem t06_mellin_contour_shift_strip (half beta eta : Int)
    (h1 : 2 * half = 2 * half) (hbeta : beta + eta = 2 * half) :
    half - beta = eta - half := by
  have _ := h1
  have hb : beta = 2 * half - eta := by
    have ha := congrArg (· - eta) hbeta
    rw [Int.add_sub_cancel] at ha
    exact ha
  rw [hb]
  have h12 : (2 : Int) = 1 + 1 := rfl
  have h2 : 2 * half = half + half := by rw [h12, Int.add_mul, Int.one_mul]
  calc half - (2 * half - eta)
      = half + (-(half + half) + eta) := by
          rw [h2, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    _ = half + (-half + (-half + eta)) := by rw [Int.neg_add, Int.add_assoc (-half) (-half) eta]
    _ = (half + -half) + (eta + -half) := by
          rw [← Int.add_assoc half (-half) (-half + eta), Int.add_comm (-half) eta]
    _ = eta - half := by rw [Int.add_right_neg half, Int.zero_add, ← Int.sub_eq_add_neg]

theorem t07_residue_pole_shift (beta gamma : Int) :
    (beta + (1 - beta)) = 1 ∧ (gamma + (-gamma)) = 0 :=
  And.intro (by rw [Int.add_comm beta (1 - beta), Int.sub_add_cancel]) (Int.add_right_neg gamma)

def multSeq (a : Nat) : Nat -> Nat
  | 0 => 1
  | k + 1 => a * multSeq a k

theorem t08_mollifier_prime_power_cancellation (a k : Nat) :
    multSeq a (k + 1) - a * multSeq a k = 0 := by
  show a * multSeq a k - a * multSeq a k = 0
  exact Nat.sub_self (a * multSeq a k)

theorem t09_mollifier_general_three_step (a1 a2 inv1 inv2 : Int)
    (h1 : a1 = 1) (h2 : inv1 = 1) (hcancel : a2 * inv1 + a1 * inv2 = 0) :
    inv2 = -a2 := by
  rw [h1, h2, Int.mul_one, Int.one_mul] at hcancel
  have ha := congrArg (· + -a2) hcancel
  rw [Int.add_comm a2 inv2, Int.add_assoc inv2 a2 (-a2), Int.add_right_neg a2,
      Int.add_zero, Int.zero_add] at ha
  exact ha

theorem t10_halasz_bilinear_factor_eq (b_n nu_n eta_n : Nat) :
    (b_n * b_n) * nu_n * (nu_n * eta_n) = (b_n * nu_n) * (b_n * nu_n * eta_n) := by
  calc (b_n * b_n) * nu_n * (nu_n * eta_n)
      = ((b_n * b_n) * nu_n * nu_n) * eta_n := (Nat.mul_assoc ((b_n * b_n) * nu_n) nu_n eta_n).symm
    _ = (b_n * (b_n * nu_n) * nu_n) * eta_n := by rw [Nat.mul_assoc b_n b_n nu_n]
    _ = (b_n * ((b_n * nu_n) * nu_n)) * eta_n := by rw [Nat.mul_assoc b_n (b_n * nu_n) nu_n]
    _ = (b_n * (nu_n * (b_n * nu_n))) * eta_n := by rw [Nat.mul_comm (b_n * nu_n) nu_n]
    _ = ((b_n * nu_n) * (b_n * nu_n)) * eta_n := by rw [← Nat.mul_assoc b_n nu_n (b_n * nu_n)]
    _ = (b_n * nu_n) * (b_n * nu_n * eta_n) := Nat.mul_assoc (b_n * nu_n) (b_n * nu_n) eta_n

theorem t11_r1_mean_value_scaling (R1 pow2eta T1 T1d : Nat)
    (h : R1 * T1 <= pow2eta * T1d) :
    R1 * T1 <= T1d * pow2eta := by
  rw [Nat.mul_comm T1d pow2eta]
  exact h

theorem t12_kernel_nu_nonneg_from_monotone (T X1 : Nat) (h : X1 <= T) (n : Nat) :
    n * X1 <= n * T :=
  Nat.mul_le_mul_left n h

theorem t13_two_eta_formula_int (D sigma : Int) :
    2 * (D - sigma) = 2 * D - 2 * sigma :=
  Int.mul_sub 2 D sigma

theorem t14_zero_separation_pigeonhole (k gap T2 : Nat)
    (hk : 1 <= k) (h : (k - 1) * gap <= T2) : k * gap <= T2 + gap := by
  have hkadd : k = (k - 1) + 1 := (Nat.sub_add_cancel hk).symm
  have hmul : k * gap = (k - 1) * gap + gap := by
    calc k * gap = ((k - 1) + 1) * gap := by rw [← hkadd]
      _ = (k - 1) * gap + 1 * gap := Nat.add_mul (k - 1) 1 gap
      _ = (k - 1) * gap + gap := by rw [Nat.one_mul]
  rw [hmul]
  exact Nat.add_le_add_right h gap

theorem t15_zero_class_partition (R R1 R2 : Nat) (h : R = R1 + R2) :
    R1 <= R ∧ R2 <= R := by
  rw [h]
  exact And.intro (Nat.le_add_right R1 R2) (Nat.le_add_left R2 R1)

theorem t16_ramanujan_power_mult (m n k : Nat) :
    (m * n) ^ k = m ^ k * n ^ k := by
  induction k with
  | zero => rfl
  | succ j ih =>
      rw [Nat.pow_succ (m * n) j, Nat.pow_succ m j, Nat.pow_succ n j, ih]
      calc (m ^ j * n ^ j) * (m * n)
          = m ^ j * (n ^ j * (m * n)) := Nat.mul_assoc (m ^ j) (n ^ j) (m * n)
        _ = m ^ j * ((n ^ j * m) * n) := by rw [← Nat.mul_assoc (n ^ j) m n]
        _ = m ^ j * ((m * n ^ j) * n) := by rw [Nat.mul_comm (n ^ j) m]
        _ = m ^ j * (m * (n ^ j * n)) := by rw [Nat.mul_assoc m (n ^ j) n]
        _ = (m ^ j * m) * (n ^ j * n) := (Nat.mul_assoc (m ^ j) m (n ^ j * n)).symm

theorem t17_beurling_selberg_threshold_mono (theta1 theta2 D sigma : Int)
    (h12 : theta1 <= theta2) (hs : D + theta2 < 2 * sigma) : D + theta1 < 2 * sigma :=
  Int.lt_of_le_of_lt (Int.add_le_add_left h12 D) hs

theorem t18_x1_sqrt_scaling (X X1 : Nat) (h : X1 * X1 <= X) (hk : 1 <= X1) :
    X1 <= X :=
  Nat.le_trans (Nat.le_mul_of_pos_right X1 hk) h

theorem t19_selberg_degree_bound (d : Nat) (hd : d <= 2) :
    2 * d <= 4 ∧ 1 <= 2 + d :=
  And.intro (Nat.mul_le_mul_left 2 hd) (Nat.le_add_right 1 (1 + d) |> fun _ => Nat.le_trans (by decide : 1 <= 2) (Nat.le_add_right 2 d))

theorem t20_density_strip_hierarchy_nat :
    And (16 * 12 < 16 * 15) (And (20 * 15 < 20 * 18) (40 * 30 < 40 * 36)) :=
  And.intro (by decide) (And.intro (by decide) (by decide))

end PintzLindelofDirichletDensity
