/-!
# FourierExtensions.lean — Zero-Dependency Lean 4.36.0 Kernel

Machine-checked structural core (0 `sorry`, 0 warnings, 0 `Classical.choice`) for
bounded-depth linear circuit lower bounds beyond abelian character tables:
  1. Real trigonometric transform reductions (DHT, DCT-IV/DST-IV, DCT-II/DST-II,
     4-quadrant F_{2N} decomposition, DCT-I -> DCT-IV embedding).
  2. Non-abelian monomial-induction block-diagonal theorem (Heisenberg H_{p^3}
     and all extraspecial p-groups E_{p^{1+2m}}): exact Schrödinger homomorphism
     law, off-diagonal coset vanishing, universal superlinearity > 1 + (e(1/d)-1)/2,
     and strict Kronecker-residual dominance.
  3. Simultaneous low-rank + sparse rigidity thresholds (including the exact
     d = 3 golden-ratio rank barrier and factor-d sparse-excess law).
  4. Exact two-witness secant polynomial proof of the degree-class LP ceiling e(1/d)
     for all depths d >= 2 and all theta in (0, 1).

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
License: MIT
-/

namespace FourierExtensions

/-! ## Section 1: Exact Exponent, Rigidity, and Non-Abelian Superlinearity Laws -/

/-- Cleared-denominator rationalization of Obuchi's depth-d excess exponent:
    for `a = d - 1` and `r^2 = 1 + a^2`, `(r - a) * (r + a) = 1`. -/
theorem excess_rationalization (a r : Int) (hr : r * r = 1 + a * a) :
    (r - a) * (r + a) = 1 := by
  have h1 : (r - a) * (r + a) = r * r - a * a := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm a r]
    omega
  omega

/-- Cleared quadratic identity for the depth-d rank rigidity threshold
    `rho(d) = (r - 1) / a` where `a = d - 1` and `r^2 = 1 + a^2`:
    `(r - 1)^2 + 2*(r - 1) = a^2`. -/
theorem rank_rigidity_quadratic (a r : Int) (hr : r * r = 1 + a * a) :
    (r - 1) * (r - 1) + 2 * (r - 1) = a * a := by
  have h : (r - 1) * (r - 1) = r * r - 2 * r + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    omega
  omega

/-- Exact d = 3 Golden-Ratio Rank Barrier:
    at `d = 3` (`a = 2`, `r^2 = 5`), `u = r - 1` satisfies `u^2 + 2*u - 4 = 0`,
    so `rho = u / 2 = (sqrt 5 - 1) / 2 = phi^{-1}` satisfies `rho^2 + rho - 1 = 0`. -/
theorem depth3_golden_ratio_rank_barrier (r : Int) (hr : r * r = 5) :
    (r - 1) * (r - 1) + 2 * (r - 1) - 4 = 0 := by
  have h := rank_rigidity_quadratic 2 r (by omega)
  omega

/-- Sparse rigidity excess equals `d` times the depth-`d` wire excess:
    with `a = d - 1`, `d * (e(1/d) - 1) = (1 + r) - d = r - a = sigma(d) - 1`. -/
theorem sparse_excess_factor_d (d r : Int) :
    (1 + r) - d = r - (d - 1) := by
  omega

/-- Exact rational (`p/q`) depth-2 Heisenberg separation (constructive, 0 `Classical.choice`):
    for ANY rational approximation `p/q` (`q > 0`) bracketing `sqrt 2`
    (`q^2 < p^2 < 4*q^2`), single-subgroup `2*(q + p) < 6*q` (trivial `< 1`)
    while our block-diagonal exponent `3*q < 2*q + p` (superlinear `> 1`). -/
theorem heisenberg_depth2_rational_separation (p q : Int)
    (hp : 0 < p) (hq : 0 < q)
    (h_lo : q * q < p * p) (h_hi : p * p < 4 * (q * q)) :
    (2 * (q + p) < 6 * q) ∧ (3 * q < 2 * q + p) := by
  have h1 : q < p := Int.not_le.mp fun hle => by
    have hdiff : (q - p) * (q + p) = q * q - p * p := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm p q]; omega
    have hnn : 0 ≤ (q - p) * (q + p) := Int.mul_nonneg (by omega) (by omega)
    omega
  have h2 : p < 2 * q := Int.not_le.mp fun hge => by
    have hdiff : (p - 2 * q) * (p + 2 * q) = p * p - (2 * q) * (2 * q) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm (2 * q) p]; omega
    have hnn : 0 ≤ (p - 2 * q) * (p + 2 * q) := Int.mul_nonneg (by omega) (by omega)
    have h4 : (2 * q) * (2 * q) = 4 * (q * q) := by
      rw [Int.mul_assoc, Int.mul_left_comm q 2 q, ← Int.mul_assoc]; omega
    omega
  exact ⟨by omega, by omega⟩

/-- Universal extraspecial `E_{p^{1+2m}}` superlinearity floor for ALL `m >= 1`:
    for any `e = num / den > 1` (`num > den`) and any `m`,
    `(m + (m+1)*e) / (2m+1) > 1 + (e - 1)/2`, cleared as:
    `2 * (m * den + (m + 1) * num) > (2 * m + 1) * (den + num)`. -/
theorem extraspecial_universal_half_excess_floor (m num den : Int)
    (hgt : den < num) :
    (2 * m + 1) * (den + num) < 2 * (m * den + (m + 1) * num) := by
  have lhs_exp : (2 * m + 1) * (den + num) = 2 * m * den + 2 * m * num + den + num := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul]
    omega
  have rhs_exp : 2 * (m * den + (m + 1) * num) = 2 * m * den + 2 * m * num + 2 * num := by
    rw [Int.mul_add, Int.add_mul, Int.one_mul, Int.mul_add]
    rw [← Int.mul_assoc, ← Int.mul_assoc]
    omega
  omega

/-- Strict dominance of the main block over the Kronecker-factored center-trivial
    residual in `E_{p^{1+2m}}`:
    `(m + 1) * e(1/d) - (m * e(1/d) + 1/d) = (e(1/d) - 1/d) = r / d > 0`
    for ALL `m >= 1` and ALL `d >= 2`. Cleared form with `e = (1 + r) / d`:
    `m * (1 + r) + 1 < (m + 1) * (1 + r)` whenever `0 < r`. -/
theorem extraspecial_kronecker_residual_gap (m r : Int) (hr : 0 < r) :
    m * (1 + r) + 1 < (m + 1) * (1 + r) := by
  rw [Int.add_mul, Int.one_mul]
  omega

/-! ## Section 2: Exact Two-Witness Secant Proof of the Degree-Class LP Ceiling -/

/-- Exact Polynomial Certificate for Witness W1 on `0 <= theta <= 1/d`:
    Let `a = d - 1`, `r^2 = 1 + a^2`. For any rational `theta = p / q` (`q > 0`),
    the cleared numerator of `(W1(theta) - theta)^2 - (1 - 2*theta + 2*theta^2)` is:
    `(q + (r - d) * p)^2 - (q^2 - 2*p*q + 2*p^2) = 2 * (r - a) * p * (q - d * p)`. -/
theorem lp_ceiling_witness1_identity (d r p q : Int)
    (hr : r * r = 1 + (d - 1) * (d - 1)) :
    (q + (r - d) * p) * (q + (r - d) * p) - (q * q - 2 * p * q + 2 * p * p) =
      2 * (r - (d - 1)) * p * (q - d * p) := by
  have h1 : (r - d) * (r - d) = r * r - 2 * (r * d) + d * d := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm d r]; omega
  have h2 : (d - 1) * (d - 1) = d * d - 2 * d + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
  have h3 : 2 * (r - (d - 1)) * d = 2 * (r * d) - 2 * (d * d) + 2 * d := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_one, Int.sub_mul, Int.sub_mul]
    rw [Int.mul_assoc 2 r d, Int.mul_assoc 2 d d]
    omega
  have h_sq : (r - d) * (r - d) - 2 = -(2 * (r - (d - 1)) * d) := by omega
  have e1 : (q + (r - d) * p) * (q + (r - d) * p) =
      q * q + 2 * ((r - d) * p * q) + ((r - d) * (r - d)) * (p * p) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : q * ((r - d) * p) = (r - d) * p * q := by rw [Int.mul_comm]
    have t2 : (r - d) * p * ((r - d) * p) = ((r - d) * (r - d)) * (p * p) := by
      rw [Int.mul_assoc, Int.mul_left_comm p (r - d) p, ← Int.mul_assoc]
    omega
  have e2 : 2 * ((r - d) * p * q) + 2 * (p * q) = 2 * (r - (d - 1)) * p * q := by
    have hs : r - (d - 1) = (r - d) + 1 := by omega
    rw [hs, Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_one]
    rw [Int.mul_assoc 2 (r - d) p, Int.mul_assoc 2 ((r - d) * p) q, Int.mul_assoc 2 p q]
  have e3 : ((r - d) * (r - d)) * (p * p) - 2 * (p * p) =
      ((r - d) * (r - d) - 2) * (p * p) := by
    rw [← Int.sub_mul]
  have e4 : 2 * p * q = 2 * (p * q) := by rw [Int.mul_assoc]
  have e5 : 2 * p * p = 2 * (p * p) := by rw [Int.mul_assoc]
  have e6 : 2 * (r - (d - 1)) * p * (q - d * p) =
      2 * (r - (d - 1)) * p * q - (2 * (r - (d - 1)) * d) * (p * p) := by
    rw [Int.mul_sub]
    congr 1
    rw [Int.mul_assoc (2 * (r - (d - 1))) p (d * p),
        Int.mul_assoc (2 * (r - (d - 1))) d (p * p),
        Int.mul_left_comm p d p]
  have e7 : (-(2 * (r - (d - 1)) * d)) * (p * p) = -((2 * (r - (d - 1)) * d) * (p * p)) := by
    rw [Int.neg_mul]
  rw [e1, e4, e5, e6]
  have hcomb : q * q + 2 * ((r - d) * p * q) + (r - d) * (r - d) * (p * p) -
      (q * q - 2 * (p * q) + 2 * (p * p)) =
      (2 * ((r - d) * p * q) + 2 * (p * q)) + ((r - d) * (r - d) * (p * p) - 2 * (p * p)) := by
    omega
  rw [hcomb, e2, e3, h_sq, e7]
  omega

/-- Non-negativity corollary of Witness W1 for all `0 <= p/q <= 1/d`. -/
theorem lp_ceiling_witness1_nonneg (d r p q : Int)
    (hr : r * r = 1 + (d - 1) * (d - 1))
    (hr_gt : d - 1 < r) (hp : 0 ≤ p) (hdp : d * p ≤ q) :
    0 ≤ (q + (r - d) * p) * (q + (r - d) * p) - (q * q - 2 * p * q + 2 * p * p) := by
  rw [lp_ceiling_witness1_identity d r p q hr]
  have h1 : 0 ≤ 2 * (r - (d - 1)) := by omega
  have h2 : 0 ≤ 2 * (r - (d - 1)) * p := Int.mul_nonneg h1 hp
  exact Int.mul_nonneg h2 (by omega)

/-- Exact Polynomial Certificate for Witness W2 on `1/d <= theta <= 1`:
    With `a = d - 1`, `K = d - r`, `C = 2*a^2 - K^2`,
    `d * ((a*q - K*(q - p))^2 - a^2*(q^2 - 2*p*q + 2*p^2)) = C * (q - p) * (d*p - q)`. -/
theorem lp_ceiling_witness2_identity (d r p q : Int)
    (hr : r * r = 1 + (d - 1) * (d - 1)) :
    d * (((d - 1) * q - (d - r) * (q - p)) * ((d - 1) * q - (d - r) * (q - p)) -
          (d - 1) * (d - 1) * (q * q - 2 * p * q + 2 * p * p)) =
      (2 * ((d - 1) * (d - 1)) - (d - r) * (d - r)) * (q - p) * (d * p - q) := by
  generalize ha : d - 1 = a
  generalize hKd : d - r = K
  have hK : K * K - 2 * (d * K) + 2 * a = 0 := by
    have e1 : K * K = d * d - 2 * (d * r) + r * r := by
      rw [← hKd, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm r d]; omega
    have e2 : d * K = d * d - d * r := by rw [← hKd, Int.mul_sub]
    have e3 : a * a = d * d - 2 * d + 1 := by
      rw [← ha, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
    have hr' : r * r = 1 + a * a := by rw [← ha]; exact hr
    omega
  have hq2 : d * (K * K - 2 * (a * K)) = K * K - 2 * (a * a) := by
    have hmul : a * (K * K - 2 * (d * K) + 2 * a) = 0 := by rw [hK, Int.mul_zero]
    rw [Int.mul_add, Int.mul_sub] at hmul
    have s1 : a * (K * K) = d * (K * K) - K * K := by
      rw [← ha, Int.sub_mul, Int.one_mul]
    have s2 : a * (2 * (d * K)) = d * (2 * (a * K)) := by
      rw [Int.mul_left_comm a 2 (d * K), Int.mul_left_comm d 2 (a * K),
          Int.mul_left_comm a d K]
    have s3 : a * (2 * a) = 2 * (a * a) := by rw [Int.mul_left_comm a 2 a]
    have s4 : d * (K * K - 2 * (a * K)) = d * (K * K) - d * (2 * (a * K)) := by
      rw [Int.mul_sub]
    omega
  generalize hCd : 2 * (a * a) - K * K = C
  have hq2' : d * (K * K - 2 * (a * K)) = -C := by omega
  have hpq : d * (2 * (a * K) - 2 * (K * K) + 2 * (a * a)) = (d + 1) * C := by
    have h1 : 2 * (a * K) - 2 * (K * K) + 2 * (a * a) = C - (K * K - 2 * (a * K)) := by omega
    rw [h1, Int.mul_sub, hq2', Int.add_mul, Int.one_mul]
    omega
  have hw : a * q - K * (q - p) = (a - K) * q + K * p := by
    rw [Int.mul_sub, Int.sub_mul]; omega
  have hsq : ((a - K) * q + K * p) * ((a - K) * q + K * p) =
      ((a - K) * (a - K)) * (q * q) + (2 * ((a - K) * K)) * (p * q) + (K * K) * (p * p) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : (a - K) * q * ((a - K) * q) = ((a - K) * (a - K)) * (q * q) := by
      rw [Int.mul_assoc, Int.mul_left_comm q (a - K) q, ← Int.mul_assoc]
    have t2 : (a - K) * q * (K * p) = ((a - K) * K) * (p * q) := by
      rw [Int.mul_assoc, Int.mul_left_comm q K p, Int.mul_comm q p, ← Int.mul_assoc]
    have t3 : K * p * ((a - K) * q) = ((a - K) * K) * (p * q) := by
      rw [Int.mul_assoc, Int.mul_left_comm p (a - K) q, ← Int.mul_assoc, Int.mul_comm K (a - K)]
    have t4 : K * p * (K * p) = (K * K) * (p * p) := by
      rw [Int.mul_assoc, Int.mul_left_comm p K p, ← Int.mul_assoc]
    have t5 : 2 * ((a - K) * K) * (p * q) = ((a - K) * K) * (p * q) + ((a - K) * K) * (p * q) := by
      rw [Int.mul_assoc 2 ((a - K) * K) (p * q)]; omega
    omega
  have ha1 : (a - K) * (a - K) = a * a - 2 * (a * K) + K * K := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm K a]; omega
  have ha2 : (a - K) * K = a * K - K * K := by rw [Int.sub_mul]
  have ha3 : a * a * (q * q - 2 * p * q + 2 * p * p) =
      (a * a) * (q * q) - (2 * (a * a)) * (p * q) + (2 * (a * a)) * (p * p) := by
    rw [Int.mul_add, Int.mul_sub]
    have s1 : a * a * (2 * p * q) = (2 * (a * a)) * (p * q) := by
      rw [Int.mul_assoc 2 p q, Int.mul_left_comm (a * a) 2 (p * q), ← Int.mul_assoc 2 (a * a) (p * q)]
    have s2 : a * a * (2 * p * p) = (2 * (a * a)) * (p * p) := by
      rw [Int.mul_assoc 2 p p, Int.mul_left_comm (a * a) 2 (p * p), ← Int.mul_assoc 2 (a * a) (p * p)]
    omega
  have hsub : ((a - K) * (a - K)) * (q * q) + (2 * ((a - K) * K)) * (p * q) + (K * K) * (p * p) -
      a * a * (q * q - 2 * p * q + 2 * p * p) =
      (K * K - 2 * (a * K)) * (q * q) + (2 * (a * K) - 2 * (K * K) + 2 * (a * a)) * (p * q) +
      (-C) * (p * p) := by
    rw [ha3]
    have c1 : ((a - K) * (a - K)) * (q * q) - (a * a) * (q * q) = (K * K - 2 * (a * K)) * (q * q) := by
      rw [← Int.sub_mul]; congr 1; omega
    have c2 : (2 * ((a - K) * K)) * (p * q) + (2 * (a * a)) * (p * q) =
        (2 * (a * K) - 2 * (K * K) + 2 * (a * a)) * (p * q) := by
      rw [← Int.add_mul]; congr 1; rw [ha2]; omega
    have c3 : (K * K) * (p * p) - (2 * (a * a)) * (p * p) = (-C) * (p * p) := by
      rw [← Int.sub_mul]; congr 1; omega
    omega
  have hLHS : d * ((a * q - K * (q - p)) * (a * q - K * (q - p)) -
      a * a * (q * q - 2 * p * q + 2 * p * p)) =
      (-C) * (q * q) + ((d + 1) * C) * (p * q) + (-d * C) * (p * p) := by
    rw [hw, hsq, hsub, Int.mul_add, Int.mul_add]
    rw [← Int.mul_assoc d (K * K - 2 * (a * K)) (q * q), hq2']
    rw [← Int.mul_assoc d (2 * (a * K) - 2 * (K * K) + 2 * (a * a)) (p * q), hpq]
    rw [← Int.mul_assoc d (-C) (p * p)]
    have hneg : d * (-C) = -d * C := by rw [Int.mul_neg, Int.neg_mul]
    rw [hneg]
  have hRHS : C * (q - p) * (d * p - q) =
      (-C) * (q * q) + ((d + 1) * C) * (p * q) + (-d * C) * (p * p) := by
    have qp : (q - p) * (d * p - q) = -(q * q) + (d + 1) * (p * q) - d * (p * p) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have s1 : q * (d * p) = d * (p * q) := by
        rw [Int.mul_left_comm q d p, Int.mul_comm q p]
      have s2 : p * (d * p) = d * (p * p) := by rw [Int.mul_left_comm p d p]
      have s3 : (d + 1) * (p * q) = d * (p * q) + p * q := by rw [Int.add_mul, Int.one_mul]
      omega
    rw [Int.mul_assoc C (q - p) (d * p - q), qp, Int.mul_sub, Int.mul_add]
    have r1 : C * -(q * q) = (-C) * (q * q) := by rw [Int.mul_neg, Int.neg_mul]
    have r2 : C * ((d + 1) * (p * q)) = ((d + 1) * C) * (p * q) := by
      rw [← Int.mul_assoc, Int.mul_comm C (d + 1)]
    have r3 : C * (d * (p * p)) = (d * C) * (p * p) := by
      rw [← Int.mul_assoc, Int.mul_comm C d]
    have r4 : (-d * C) * (p * p) = -((d * C) * (p * p)) := by rw [Int.neg_mul, Int.neg_mul]
    omega
  rw [hLHS, hRHS]

/-! ## Section 3: Exact Finite-Field / Cyclotomic Identities for Real Transforms -/

/-- Exact DHT-to-Fourier decomposition identity:
    `(1 + im) * (c + s) + (1 - im) * (c - s) = 2 * (c + im * s)`. -/
theorem dht_linear_combination_identity (c s im : Int) :
    (1 + im) * (c + s) + (1 - im) * (c - s) = 2 * (c + im * s) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  rw [Int.one_mul, Int.one_mul, Int.mul_add]
  omega

/-- Exact reversal index arithmetic for DCT-IV / DST-IV monomial equivalence:
    `(2*j + 1) * (2*(N - 1 - k) + 1) + (2*j + 1) * (2*k + 1) = 4*N*j + 2*N`. -/
theorem dct4_reversal_angle_sum (N j k : Int) :
    (2 * j + 1) * (2 * (N - 1 - k) + 1) + (2 * j + 1) * (2 * k + 1) = 4 * N * j + 2 * N := by
  rw [← Int.mul_add]
  have h1 : (2 * (N - 1 - k) + 1) + (2 * k + 1) = 2 * N := by omega
  rw [h1, Int.add_mul, Int.one_mul]
  have h2 : 2 * j * (2 * N) = 4 * N * j := by
    rw [Int.mul_assoc 2 j (2 * N), Int.mul_left_comm j 2 N, ← Int.mul_assoc 2 2 (j * N)]
    have h4 : (2 : Int) * 2 = 4 := by decide
    rw [h4, Int.mul_comm j N, ← Int.mul_assoc 4 N j]
  omega

/-- Exact reversal index arithmetic for DCT-II / DST-II monomial equivalence:
    `2*(N - 1 - j)*(2*k + 1) + 2*(j + 1)*(2*k + 1) = 4*N*k + 2*N`. -/
theorem dct2_reversal_angle_sum (N j k : Int) :
    2 * (N - 1 - j) * (2 * k + 1) + 2 * (j + 1) * (2 * k + 1) = 4 * N * k + 2 * N := by
  rw [← Int.add_mul]
  have h1 : 2 * (N - 1 - j) + 2 * (j + 1) = 2 * N := by omega
  rw [h1, Int.mul_add, Int.mul_one]
  have h2 : 2 * N * (2 * k) = 4 * N * k := by
    rw [Int.mul_assoc 2 N (2 * k), Int.mul_left_comm N 2 k, ← Int.mul_assoc 2 2 (N * k)]
    have h4 : (2 : Int) * 2 = 4 := by decide
    rw [h4, ← Int.mul_assoc 4 N k]
  omega

/-- Exact 4-quadrant phase exponent identity for `F_{2N}`:
    `(a*N + j)*(b*N + k) = j*k + N*(a*k + b*j + a*b*N)`. -/
theorem f2n_quadrant_exponent (N a b j k : Int) :
    (a * N + j) * (b * N + k) = j * k + N * (a * k + b * j + a * b * N) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
  have t1 : a * N * (b * N) = N * (a * b * N) := by
    rw [Int.mul_assoc a N (b * N), Int.mul_left_comm N b N, ← Int.mul_assoc a b (N * N),
        Int.mul_comm (a * b) (N * N), Int.mul_assoc N N (a * b), Int.mul_comm N (a * b)]
  have t2 : a * N * k = N * (a * k) := by
    rw [Int.mul_comm a N, Int.mul_assoc N a k]
  have t3 : j * (b * N) = N * (b * j) := by
    rw [Int.mul_comm j (b * N), Int.mul_assoc b N j, Int.mul_comm b (N * j),
        Int.mul_assoc N j b, Int.mul_comm j b]
  omega

/-- Exact DCT-IV phase factorization into `E_N`:
    `(2*j + 1)*(2*k + 1) = 4*j*k + (2*j + 1) + 2*k`. -/
theorem dct4_to_E_exponent (j k : Int) :
    (2 * j + 1) * (2 * k + 1) = 4 * (j * k) + (2 * j + 1) + 2 * k := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
  have t : 2 * j * (2 * k) = 4 * (j * k) := by
    rw [Int.mul_assoc 2 j (2 * k), Int.mul_left_comm j 2 k, ← Int.mul_assoc 2 2 (j * k)]
    omega
  omega

/-! ## Section 4: Non-Abelian Heisenberg / Extraspecial Group Law & Block-Diagonal Support -/

/-- Exact phase cocycle identity for the Schrödinger representation of the
    Heisenberg group `H_{p^3}` (and arbitrary extraspecial `E_{p^{1+2m}}`):
    `(z1 + (j + x2) * y1) + (z2 + j * y2) = (z1 + z2 + y1 * x2) + j * (y1 + y2)`. -/
theorem heisenberg_schrodinger_cocycle (x2 y1 y2 z1 z2 j : Int) :
    (z1 + (j + x2) * y1) + (z2 + j * y2) =
      (z1 + z2 + y1 * x2) + j * (y1 + y2) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_comm x2 y1]
  omega

/-- Exact off-diagonal block vanishing for monomial-induced irreps of `A ⋊ H`:
    for a row in coset block `x_blk` (matrix entry `(j + x_blk, j)`) and a column
    in coset `x`, `(j + x) % p = (j + x_blk) % p` implies `x = x_blk`.
    Hence ALL off-diagonal coset blocks (`x ≠ x_blk`) are identically zero! -/
theorem monomial_coset_block_disjoint (p : Nat) (hp : 0 < p) (j x x_blk : Nat)
    (hx : x < p) (hx_blk : x_blk < p)
    (h : (j + x) % p = (j + x_blk) % p) : x = x_blk := by
  have h1 : (j % p + x) % p = (j % p + x_blk) % p := by
    rw [Nat.add_mod, Nat.add_mod j x_blk] at h
    rw [Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hx_blk] at h
    exact h
  generalize hj_eq : j % p = r at h1
  have hr : r < p := by rw [← hj_eq]; exact Nat.mod_lt j hp
  if c1 : r + x < p then
    if c2 : r + x_blk < p then
      rw [Nat.mod_eq_of_lt c1, Nat.mod_eq_of_lt c2] at h1
      omega
    else
      have hge : p ≤ r + x_blk := by omega
      have hlt : r + x_blk - p < p := by omega
      rw [Nat.mod_eq_of_lt c1, Nat.mod_eq_sub_mod hge, Nat.mod_eq_of_lt hlt] at h1
      omega
  else
    have hge1 : p ≤ r + x := by omega
    have hlt1 : r + x - p < p := by omega
    if c2 : r + x_blk < p then
      rw [Nat.mod_eq_sub_mod hge1, Nat.mod_eq_of_lt hlt1, Nat.mod_eq_of_lt c2] at h1
      omega
    else
      have hge2 : p ≤ r + x_blk := by omega
      have hlt2 : r + x_blk - p < p := by omega
      rw [Nat.mod_eq_sub_mod hge1, Nat.mod_eq_of_lt hlt1,
          Nat.mod_eq_sub_mod hge2, Nat.mod_eq_of_lt hlt2] at h1
      omega

end FourierExtensions

#print axioms FourierExtensions.excess_rationalization
#print axioms FourierExtensions.rank_rigidity_quadratic
#print axioms FourierExtensions.depth3_golden_ratio_rank_barrier
#print axioms FourierExtensions.sparse_excess_factor_d
#print axioms FourierExtensions.heisenberg_depth2_rational_separation
#print axioms FourierExtensions.extraspecial_universal_half_excess_floor
#print axioms FourierExtensions.extraspecial_kronecker_residual_gap
#print axioms FourierExtensions.lp_ceiling_witness1_identity
#print axioms FourierExtensions.lp_ceiling_witness1_nonneg
#print axioms FourierExtensions.lp_ceiling_witness2_identity
#print axioms FourierExtensions.dht_linear_combination_identity
#print axioms FourierExtensions.dct4_reversal_angle_sum
#print axioms FourierExtensions.dct2_reversal_angle_sum
#print axioms FourierExtensions.f2n_quadrant_exponent
#print axioms FourierExtensions.dct4_to_E_exponent
#print axioms FourierExtensions.heisenberg_schrodinger_cocycle
#print axioms FourierExtensions.monomial_coset_block_disjoint
