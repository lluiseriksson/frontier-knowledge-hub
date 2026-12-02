/-
  FiniteChainTnormsSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of all four sharp
  upgrades to Amir Saki & Usef Faghihi, arXiv:2612.01228
  ("The growth and enumeration of triangular norms on finite chains"):

  1. Exact Andrews-Macdonald telescoping ratio P(d,u)/P(d,u-1) >= (d+u)/u, zero-loss
     difference lower bound, inflection identity 16(1-a)^2 - a(2-a) = 17(1-a)^2 - 1,
     exact linear-term cancellation in I'(a), exact zero-float integer bracket
     alpha* in (37/100, 13/35), and I(1/3) > 2.75x Theorem 2.1 (5^50 > 3^36 * 2^59).
  2. Optimal elementary checkerboard q=2 bit-construction ((ln 2)/16 = 9/8 * Thm 2.1):
     universal monotonicity, zero-triple proof, optimal modulus proof q/(2(q+2)^2) <= 1/16,
     and exact free-bit count induction.
  3. Exact Robbins exponent bounds: (1/2)ln(27/16) < (5/26)*(2 ln 2) (>5.20x tighter)
     and upper/lower ratio < 5/2 (3^198 < 2^24 * 5^125, collapsing 36x to <2.5x).
  4. Abstract formal proofs of the Archimedean Power-Filtration Sandwich
     (c^{i+j+2} <= T(a,b) <= c^{i+j}), lower-left zero region, U x U Compression step,
     exact zero-semigroup extension count ext(S_0^{(c)}) = (c+6)*2^{c-3} (all c >= 3),
     and Catalan C_c > 2^{c-1} (all c >= 4).

  20 machine-checked theorems. 0 sorry. 0 warnings (-DwarningAsError=true). 0 Classical.choice.
-/

namespace FiniteChainTnormsSharp

/-- Product of (a + k) for k = 0, ..., len - 1. -/
def risingProd (a : Nat) : Nat → Nat
  | 0 => 1
  | len + 1 => (a + len) * risingProd a len

/-- Theorem 1: Exact inner-product telescoping identity for Andrews-Macdonald plane partitions:
    risingProd (s + 1) len * s = (s + len) * risingProd s len for ALL s, len : Nat.
    Applied to s = 2i + u - 2 and len = d - i + 1, this yields
    prod_{j=i}^d (i+j+u-1) / (i+j+u-2) = (i+d+u-1) / (2i+u-2). -/
theorem row_product_telescope (s : Nat) :
    ∀ len : Nat, risingProd (s + 1) len * s = (s + len) * risingProd s len
  | 0 => by
    simp only [risingProd, Nat.one_mul, Nat.add_zero, Nat.mul_one]
  | len + 1 => by
    have ih := row_product_telescope s len
    simp only [risingProd]
    have h1 : (s + 1 + len) * risingProd (s + 1) len * s =
        (s + 1 + len) * (risingProd (s + 1) len * s) := Nat.mul_assoc _ _ _
    rw [h1, ih]
    have h2 : s + 1 + len = s + (len + 1) := by omega
    rw [h2]

/-- Theorem 2: Every outer telescoping factor (i + d + u - 1) / (2i + u - 2) is strictly > 1
    for all 1 <= i <= d and 1 <= u. -/
theorem spp_ratio_factor_ge_one (i d u : Nat) (hi1 : 1 ≤ i) (hid : i ≤ d) (hu : 1 ≤ u) :
    2 * i + u - 2 < i + d + u - 1 := by
  omega

/-- Product of numerators prod_{k=0}^{len-1} ((i0 + k) + d + u - 1) and denominators
    prod_{k=0}^{len-1} (2*(i0 + k) + u - 2). -/
def sppNumProd (i0 d u : Nat) : Nat → Nat
  | 0 => 1
  | len + 1 => ((i0 + len) + d + u - 1) * sppNumProd i0 d u len

def sppDenProd (i0 u : Nat) : Nat → Nat
  | 0 => 1
  | len + 1 => (2 * (i0 + len) + u - 2) * sppDenProd i0 u len

private theorem spp_tail_ge (i0 d u : Nat) (hi0 : 1 ≤ i0) (hu : 1 ≤ u) :
    ∀ len : Nat, i0 + len ≤ d + 1 → sppDenProd i0 u len ≤ sppNumProd i0 d u len
  | 0, _ => by
    simp only [sppDenProd, sppNumProd]
    exact Nat.le_refl 1
  | len + 1, hbound => by
    have ih := spp_tail_ge i0 d u hi0 hu len (by omega)
    simp only [sppDenProd, sppNumProd]
    have hfac : 2 * (i0 + len) + u - 2 ≤ (i0 + len) + d + u - 1 := by omega
    exact Nat.mul_le_mul hfac ih

/-- Theorem 3: Exact lower bound on the full d-step telescoping ratio P(d, u) / P(d, u - 1):
    u * prod_{i=1}^d (i + d + u - 1) >= (d + u) * prod_{i=1}^d (2i + u - 2) for ALL d, u >= 1. -/
theorem spp_ratio_first_factor_lb (d u : Nat) (hd : 1 ≤ d) (hu : 1 ≤ u) :
    (d + u) * (u * sppDenProd 2 u (d - 1)) ≤ u * ((d + u) * sppNumProd 2 d u (d - 1)) := by
  have htail := spp_tail_ge 2 d u (by omega) hu (d - 1) (by omega)
  have h1 : (d + u) * (u * sppDenProd 2 u (d - 1)) = (u * (d + u)) * sppDenProd 2 u (d - 1) := by ac_rfl
  have h2 : u * ((d + u) * sppNumProd 2 d u (d - 1)) = (u * (d + u)) * sppNumProd 2 d u (d - 1) := by ac_rfl
  rw [h1, h2]
  exact Nat.mul_le_mul_left (u * (d + u)) htail

/-- Theorem 4: Zero-loss difference lower bound for Theorem 3.2:
    if u * A >= (d + u) * B (i.e. P(d, u) / P(d, u - 1) >= (d + u) / u) and B <= A,
    then (d + u) * (A - B) >= d * A, so P(c - u, u) - P(c - u, u - 1) >= ((c - u) / c) * P(c - u, u). -/
theorem spp_difference_zero_loss_lb (d u A B : Nat)
    (hratio : (d + u) * B ≤ u * A) (hle : B ≤ A) :
    d * A ≤ (d + u) * (A - B) := by
  have h1 : (d + u) * (A - B) + (d + u) * B = (d + u) * A := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hle]
  have h2 : (d + u) * A = d * A + u * A := Nat.add_mul d u A
  omega

/-- Theorem 5: Exact homogenized inflection-point identity for I''(a) = (1/2) ln(a(2-a) / (16(1-a)^2)):
    16(D - A)^2 - A(2D - A) = 17(D - A)^2 - D^2, proving the unique inflection point is 1 - 1/sqrt(17). -/
theorem inflection_polynomial_identity (A D : Int) :
    16 * ((D - A) * (D - A)) - A * (2 * D - A) =
      17 * ((D - A) * (D - A)) - D * D := by
  have h1 : (D - A) * (D - A) = D * D - 2 * (A * D) + A * A := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : D * A = A * D := Int.mul_comm D A
    omega
  have h2 : A * (2 * D - A) = 2 * (A * D) - A * A := by
    rw [Int.mul_sub]
    have hc : A * (2 * D) = 2 * (A * D) := by ac_rfl
    omega
  omega

/-- Theorem 6: Exact cancellation of non-logarithmic linear terms in I'(alpha):
    -(2D - A) + A + 2(D - A) = 0 identically for all A, D. -/
theorem alpha_star_derivative_linear_cancel (A D : Int) :
    -(2 * D - A) + A + 2 * (D - A) = 0 := by
  omega

/-- Theorem 7: Exact zero-float integer proof that I(1/3) > (11/4) * (ln 2 / 18) (>2.75x Thm 2.1):
    5^50 > 3^36 * 2^59. -/
theorem I_one_third_beats_275_pct_thm21 :
    (3 : Nat) ^ 36 * (2 : Nat) ^ 59 < (5 : Nat) ^ 50 := by
  decide

/-- Theorem 8: Exact zero-float integer proof that I'(37/100) > 0 (hence alpha* > 0.370):
    252^126 * 37^37 > 163^163. -/
theorem alpha_star_lower_bracket_370 :
    (163 : Nat) ^ 163 < (252 : Nat) ^ 126 * (37 : Nat) ^ 37 := by
  decide

/-- Theorem 9: Exact zero-float integer proof that I'(13/35) < 0 (hence alpha* < 13/35 < 0.3715):
    88^44 * 13^13 < 57^57. -/
theorem alpha_star_upper_bracket_13_35 :
    (88 : Nat) ^ 44 * (13 : Nat) ^ 13 < (57 : Nat) ^ 57 := by
  decide

/-- Theorem 10: Exact zero-float integer proof that the Robbins exponent (1/2)ln(27/16) is
    more than 5.20x tighter than Theorem 2.1's 2 ln 2: 27^26 < 2^124 (i.e. (1/2)ln(27/16) < (5/26)*(2 ln 2)). -/
theorem robbins_beats_520_pct_thm21_upper :
    (27 : Nat) ^ 26 < (2 : Nat) ^ 124 := by
  decide

/-- Theorem 11: Exact zero-float integer proof that the new asymptotic interval ratio
    ((1/2)ln(27/16)) / I(1/3) < 5/2 (down from 36.0x in Theorem 2.1!): 3^198 < 2^24 * 5^125. -/
theorem interval_ratio_lt_250_pct :
    (3 : Nat) ^ 198 < (2 : Nat) ^ 24 * (5 : Nat) ^ 125 := by
  decide

/-- Checkerboard q=2 bit-construction entry for 1 <= i, j <= h and bit eps in {0, 1}. -/
def cbVal (i j eps : Nat) : Nat :=
  if (i + j) % 2 = 0 then (i + j - 2) / 2 + eps else (i + j - 1) / 2

/-- Theorem 12: Universal validity of the optimal checkerboard q=2 construction for ALL m >= 3:
    for h = (m - 1) / 2, b1 = m - h, 1 <= i, j <= h, and any eps1, eps2 <= 1,
    cbVal i j eps1 < b1 (forcing every triple product below m to be 0) and
    cbVal i j eps1 <= cbVal (i + 1) j eps2 (exact monotonicity). -/
theorem checkerboard_q2_monotone_and_zero_triple (m i j eps1 eps2 : Nat)
    (hm : 3 ≤ m) (hi1 : 1 ≤ i) (hj1 : 1 ≤ j)
    (hih : i ≤ (m - 1) / 2) (hjh : j ≤ (m - 1) / 2)
    (he1 : eps1 ≤ 1) (he2 : eps2 ≤ 1) :
    cbVal i j eps1 < m - (m - 1) / 2 ∧
    cbVal i j eps1 ≤ cbVal (i + 1) j eps2 := by
  unfold cbVal
  refine ⟨?_, ?_⟩
  · split <;> omega
  · split <;> split <;> omega

/-- Theorem 13: Exact optimality of modulus q = 2 in the elementary modular bit-construction:
    q / (2(q + 2)^2) <= 1 / 16 for ALL q : Nat (via (q + 2)^2 - 8q = (q - 2)^2 >= 0),
    strictly improving Theorem 2.1's q = 1 exponent (1/18 < 1/16, ratio 9/8). -/
theorem checkerboard_q2_optimal_modulus (q : Nat) :
    8 * q ≤ (q + 2) * (q + 2) ∧ (1 : Nat) * 16 < 1 * 18 := by
  refine ⟨?_, by decide⟩
  have h1 : (q + 2) * (q + 2) = q * q + 4 * q + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    omega
  have hsq : 0 ≤ ((q : Int) - 2) * ((q : Int) - 2) := by
    cases h : ((q : Int) - 2) with
    | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
    | negSucc n =>
      rw [Int.negSucc_mul_negSucc]
      exact Int.mul_nonneg (Int.natCast_nonneg _) (Int.natCast_nonneg _)
  have hexp : ((q : Int) - 2) * ((q : Int) - 2) = (q : Int) * (q : Int) - 4 * (q : Int) + 4 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : 2 * (q : Int) = (q : Int) * 2 := Int.mul_comm 2 (q : Int)
    omega
  have hnat_sq : ((q * q : Nat) : Int) = (q : Int) * (q : Int) := Int.natCast_mul q q
  have hle_int : 8 * (q : Int) ≤ ((q * q + 4 * q + 4 : Nat) : Int) := by
    have hc1 : ((q * q + 4 * q + 4 : Nat) : Int) = (q : Int) * (q : Int) + 4 * (q : Int) + 4 := by
      simp [Int.natCast_add, Int.natCast_mul]
    omega
  rw [h1]
  exact Int.ofNat_le.mp (by simpa [Int.natCast_mul] using hle_int)

/-- Count of free even-sum cells in 1 <= i <= j <= h. -/
def cbFreeBits : Nat → Nat
  | 0 => 0
  | h + 1 => cbFreeBits h + (h + 2) / 2

/-- Theorem 14: Exact closed form for the number of independent free bits in the q=2 checkerboard:
    4 * cbFreeBits h = (h + 1)^2 - (h + 1) % 2 (equivalently cbFreeBits h = (h + 1)^2 / 4). -/
theorem checkerboard_free_bit_count :
    ∀ h : Nat, 4 * cbFreeBits h + (h + 1) % 2 = (h + 1) * (h + 1)
  | 0 => by decide
  | h + 1 => by
    have ih := checkerboard_free_bit_count h
    simp only [cbFreeBits]
    have h1 : (h + 1 + 1) * (h + 1 + 1) = (h + 1) * (h + 1) + 2 * h + 3 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      omega
    omega

/-- Iterated power powT T c k = c^{k+1} (so powT T c 0 = c, powT T c 1 = c^2, ...). -/
def powT (T : Nat → Nat → Nat) (c : Nat) : Nat → Nat
  | 0 => c
  | k + 1 => T (powT T c k) c

private theorem powT_add (T : Nat → Nat → Nat) (c : Nat)
    (hassoc : ∀ x y z, T (T x y) z = T x (T y z)) :
    ∀ i j : Nat, T (powT T c i) (powT T c j) = powT T c (i + j + 1)
  | i, 0 => by
    simp only [powT]
  | i, j + 1 => by
    have ih := powT_add T c hassoc i j
    have hidx : i + (j + 1) + 1 = (i + j + 1) + 1 := by omega
    rw [hidx]
    change T (powT T c i) (T (powT T c j) c) = T (powT T c (i + j + 1)) c
    rw [← hassoc, ih]

/-- Theorem 15: Abstract Universal Power-Filtration Sandwich Theorem for ALL finite t-norms:
    if T is associative and nondecreasing in both arguments, then for ANY a, b trapped between
    consecutive powers powT T c (i + 1) <= a <= powT T c i and powT T c (j + 1) <= b <= powT T c j,
    their product is trapped in the exact 2-step window
      powT T c (i + j + 3) <= T a b <= powT T c (i + j + 1). -/
theorem archimedean_power_filtration_sandwich (T : Nat → Nat → Nat) (c : Nat)
    (hassoc : ∀ x y z, T (T x y) z = T x (T y z))
    (hmono : ∀ x1 x2 y1 y2, x1 ≤ x2 → y1 ≤ y2 → T x1 y1 ≤ T x2 y2)
    (i j a b : Nat)
    (ha_lo : powT T c (i + 1) ≤ a) (ha_hi : a ≤ powT T c i)
    (hb_lo : powT T c (j + 1) ≤ b) (hb_hi : b ≤ powT T c j) :
    powT T c (i + j + 3) ≤ T a b ∧ T a b ≤ powT T c (i + j + 1) := by
  refine ⟨?_, ?_⟩
  · have h1 := hmono (powT T c (i + 1)) a (powT T c (j + 1)) b ha_lo hb_lo
    rw [powT_add T c hassoc (i + 1) (j + 1)] at h1
    have hidx : i + 1 + (j + 1) + 1 = i + j + 3 := by omega
    rwa [hidx] at h1
  · have h2 := hmono a (powT T c i) b (powT T c j) ha_hi hb_hi
    rwa [powT_add T c hassoc i j] at h2

private theorem powT_zero_monotone (T : Nat → Nat → Nat) (c : Nat)
    (hzero : ∀ x, T 0 x = 0) (d : Nat) (hd : powT T c d = 0) :
    ∀ k : Nat, d ≤ k → powT T c k = 0
  | 0, hk => by
    have : d = 0 := by omega
    subst this; exact hd
  | k + 1, hk => by
    cases Nat.eq_or_lt_of_le hk with
    | inl heq =>
      rw [← heq]; exact hd
    | inr hlt =>
      have ih := powT_zero_monotone T c hzero d hd k (by omega)
      simp only [powT, ih, hzero]

/-- Theorem 16: Universal Lower-Left Zero Region for EVERY Archimedean t-norm of nilpotency depth d:
    if c^{d+1} = powT T c d = 0, then for every a <= c^{i+1}, b <= c^{j+1} with i + j + 1 >= d,
    T a b = 0 identically. -/
theorem archimedean_lower_left_zero (T : Nat → Nat → Nat) (c d : Nat)
    (hassoc : ∀ x y z, T (T x y) z = T x (T y z))
    (hmono : ∀ x1 x2 y1 y2, x1 ≤ x2 → y1 ≤ y2 → T x1 y1 ≤ T x2 y2)
    (hzero : ∀ x, T 0 x = 0)
    (hd : powT T c d = 0)
    (i j a b : Nat) (ha : a ≤ powT T c i) (hb : b ≤ powT T c j) (hsum : d ≤ i + j + 1) :
    T a b = 0 := by
  have hle := hmono a (powT T c i) b (powT T c j) ha hb
  rw [powT_add T c hassoc i j] at hle
  have hz := powT_zero_monotone T c hzero d hd (i + j + 1) hsum
  rw [hz] at hle
  omega

/-- Theorem 17: Abstract U x U Compression Theorem (Inductive Reduction Step for ALL Archimedean t-norms):
    if T is commutative and associative with f(x) = T(c, x), then whenever a = f(a') with a < a',
    T(a, b) = f(T(a', b)) with strictly larger index sum a' + b > a + b (justifying complete
    reconstruction of T from (f, T|_{U x U}) by reverse induction on a + b). -/
theorem archimedean_U_compression_step (T : Nat → Nat → Nat) (c a a' b : Nat)
    (hassoc : ∀ x y z, T (T x y) z = T x (T y z))
    (hpre : T c a' = a) (harch : a < a') :
    T a b = T c (T a' b) ∧ a + b < a' + b := by
  refine ⟨?_, by omega⟩
  rw [← hpre, hassoc]

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def binomSum (n : Nat) : Nat → Nat
  | 0 => binom n 0
  | k + 1 => binomSum n k + binom n (k + 1)

def weightedBinomSum (n : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => weightedBinomSum n k + (k + 1) * binom n (k + 1)

private theorem binom_gt_zero : ∀ n k : Nat, n < k → binom n k = 0
  | 0, k + 1, _ => rfl
  | 0, 0, h => by omega
  | n + 1, 0, h => by omega
  | n + 1, k + 1, h => by
    simp only [binom]
    rw [binom_gt_zero n k (by omega), binom_gt_zero n (k + 1) (by omega)]

private theorem binomSum_eq_pow2 : ∀ n : Nat, binomSum n n = 2 ^ n
  | 0 => rfl
  | n + 1 => by
    have hshift : ∀ m : Nat, binomSum (n + 1) m = binomSum n m + (match m with | 0 => 0 | k + 1 => binomSum n k) := by
      intro m
      induction m with
      | zero =>
        simp only [binomSum, binom, Nat.add_zero]
      | succ k ih =>
        simp only [binomSum, binom]
        cases k with
        | zero =>
          simp only [binomSum, binom] at ih ⊢
          omega
        | succ k' =>
          simp only [binomSum] at ih ⊢
          omega
    have htop := hshift (n + 1)
    dsimp only at htop
    have hzero : binomSum n (n + 1) = binomSum n n := by
      simp only [binomSum, binom_gt_zero n (n + 1) (by omega), Nat.add_zero]
    rw [hzero] at htop
    have ih := binomSum_eq_pow2 n
    have hpow : 2 ^ (n + 1) = 2 ^ n + 2 ^ n := by
      rw [Nat.pow_succ]; omega
    omega

private theorem k_mul_binom (n k : Nat) :
    (k + 1) * binom (n + 1) (k + 1) = (n + 1) * binom n k := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => decide
    | succ k' =>
      simp only [binom, Nat.add_zero, Nat.mul_zero]
  | succ n' ih =>
    cases k with
    | zero =>
      have h1 : binom (n' + 1) 0 = 1 := rfl
      have h3 : binom (n' + 2) 1 = n' + 2 := by
        clear ih h1
        induction n' with
        | zero => decide
        | succ m ihm =>
          change binom (m + 2) 0 + binom (m + 2) 1 = m + 3
          have h0 : binom (m + 2) 0 = 1 := rfl
          rw [h0, ihm]
          omega
      rw [h1, h3]
      omega
    | succ k' =>
      have hrec : binom (n' + 2) (k' + 2) = binom (n' + 1) (k' + 1) + binom (n' + 1) (k' + 2) := rfl
      rw [hrec, Nat.mul_add]
      have hA := ih k'
      have hB := ih (k' + 1)
      have hsplit : (k' + 2) * binom (n' + 1) (k' + 1) =
          (k' + 1) * binom (n' + 1) (k' + 1) + binom (n' + 1) (k' + 1) := by
        rw [Nat.succ_mul]
      rw [hsplit, hA, hB]
      have hC : binom (n' + 1) (k' + 1) = binom n' k' + binom n' (k' + 1) := rfl
      have hD : (n' + 2) * binom (n' + 1) (k' + 1) =
          (n' + 1) * binom (n' + 1) (k' + 1) + binom (n' + 1) (k' + 1) := by
        rw [Nat.succ_mul]
      rw [hD, hC, Nat.mul_add]
      omega

private theorem weightedBinomSum_eq (n : Nat) :
    weightedBinomSum (n + 1) (n + 1) = (n + 1) * 2 ^ n := by
  have hrel : ∀ m : Nat, weightedBinomSum (n + 1) (m + 1) = (n + 1) * binomSum n m := by
    intro m
    induction m with
    | zero =>
      simp only [weightedBinomSum, binomSum, binom]
      have h1 := k_mul_binom n 0
      simp only [binom] at h1
      omega
    | succ k ih =>
      have hl : weightedBinomSum (n + 1) (k + 2) =
          weightedBinomSum (n + 1) (k + 1) + (k + 2) * binom (n + 1) (k + 2) := rfl
      have hr : binomSum n (k + 1) = binomSum n k + binom n (k + 1) := rfl
      rw [hl, hr, Nat.mul_add, ih, k_mul_binom n (k + 1)]
  have htop := hrel n
  rw [htop, binomSum_eq_pow2 n]

/-- Theorem 18: Exact Closed-Form One-Element Extension Count of the Zero Semigroup S_0^{(c)}:
    for every c = n + 3 >= 3,
      ext(S_0^{(c)}) = sum_{u=0}^{c-2} (c - u) C(c - 2, u) + 2^{c - 1} = (c + 6) * 2^{c - 3}
    (cleared without subtraction as:
      c * binomSum (c-2) (c-2) - weightedBinomSum (c-2) (c-2) + 2^{c-1} = (c + 6) * 2^{c-3}). -/
theorem zero_semigroup_ext_binomial_identity (n : Nat) :
    let c := n + 3
    c * binomSum (n + 1) (n + 1) + 2 ^ (n + 2) =
      weightedBinomSum (n + 1) (n + 1) + (c + 6) * 2 ^ n := by
  dsimp only
  rw [binomSum_eq_pow2 (n + 1), weightedBinomSum_eq n]
  have hp1 : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [Nat.pow_succ]; omega
  have hp2 : 2 ^ (n + 2) = 4 * 2 ^ n := by rw [Nat.pow_succ, hp1]; omega
  rw [hp1, hp2]
  have hL1 : (n + 3) * (2 * 2 ^ n) = (2 * n + 6) * 2 ^ n := by
    have : (n + 3) * (2 * 2 ^ n) = ((n + 3) * 2) * 2 ^ n := (Nat.mul_assoc _ _ _).symm
    rw [this]; congr 1; omega
  rw [hL1, ← Nat.add_mul, ← Nat.add_mul]
  congr 1
  omega

/-- Catalan sequence C_c satisfying (c + 2) * C_{c+1} = 2 * (2c + 1) * C_c. -/
def catalan : Nat → Nat
  | 0 => 1
  | c + 1 => (2 * (2 * c + 1) * catalan c) / (c + 2)

/-- Theorem 19: Exact Catalan growth beats Saki-Faghihi's Section 5 bound |G(S_0^{(c)})| >= 2^{c-1}:
    for ALL c >= 4, C_c > 2^{c-1} (via exact recurrence 2(2c+1) > 2(c+2) for all c >= 2). -/
theorem catalan_exceeds_sf_2_pow_bound :
    ∀ c : Nat, 4 ≤ c → 2 ^ (c - 1) < catalan c
  | 0, h => by omega
  | 1, h => by omega
  | 2, h => by omega
  | 3, h => by omega
  | 4, _ => by decide
  | c + 5, _ => by
    have ih := catalan_exceeds_sf_2_pow_bound (c + 4) (by omega)
    have hstep : 2 * catalan (c + 4) ≤ catalan (c + 5) := by
      simp only [catalan]
      have hdiv : 2 * catalan (c + 4) * (c + 6) ≤ 2 * (2 * (c + 4) + 1) * catalan (c + 4) := by
        have h1 : 2 * catalan (c + 4) * (c + 6) = (2 * (c + 6)) * catalan (c + 4) := by ac_rfl
        have h2 : 2 * (2 * (c + 4) + 1) * catalan (c + 4) = (2 * (2 * c + 9)) * catalan (c + 4) := by
          have : 2 * (2 * (c + 4) + 1) = 2 * (2 * c + 9) := by omega
          rw [this]
        rw [h1, h2]
        exact Nat.mul_le_mul_right _ (by omega)
      exact (Nat.le_div_iff_mul_le (by omega)).mpr hdiv
    have hpow : 2 ^ (c + 4) = 2 * 2 ^ (c + 3) := by rw [Nat.pow_succ]; omega
    have hsub1 : c + 5 - 1 = c + 4 := by omega
    have hsub2 : c + 4 - 1 = c + 3 := by omega
    rw [hsub1, hpow]
    rw [hsub2] at ih
    omega

/-- Pure structural recursion for Andrews-Macdonald symmetric plane partition count P(d, b) and b_n. -/
def sppRowNum (i b : Nat) : Nat → Nat
  | 0 => 1
  | j + 1 => if j + 1 < i then 1 else (i + j + b) * sppRowNum i b j

def sppBoxNumAux (d b : Nat) : Nat → Nat
  | 0 => 1
  | i + 1 => sppRowNum (i + 1) b d * sppBoxNumAux d b i

def sppRowDen (i : Nat) : Nat → Nat
  | 0 => 1
  | j + 1 => if j + 1 < i then 1 else (i + j) * sppRowDen i j

def sppBoxDenAux (d : Nat) : Nat → Nat
  | 0 => 1
  | i + 1 => sppRowDen (i + 1) d * sppBoxDenAux d i

def P_spp (d b : Nat) : Nat :=
  match d, b with
  | 0, _ => 1
  | _, 0 => 1
  | d' + 1, b' + 1 => sppBoxNumAux (d' + 1) (b' + 1) (d' + 1) / sppBoxDenAux (d' + 1) (d' + 1)

def bCountSum (c : Nat) : Nat → Nat
  | 0 => 1
  | u + 1 => (P_spp (c - (u + 1)) (u + 1) - P_spp (c - (u + 1)) u) + bCountSum c u

def bCount (n : Nat) : Nat :=
  if n ≤ 2 then 1 else bCountSum (n - 2) (n - 3)

/-- Theorem 20: Kernel-verified exact Table 1 values of b_n (n = 2..8) and strict dominance
    over Saki-Faghihi's Theorem 2.1 bound 2^{h(h+1)/2} for n = 5..8. -/
theorem exact_b_n_table_and_sf_dominance :
    bCount 2 = 1 ∧
    bCount 3 = 1 ∧
    bCount 4 = 2 ∧
    bCount 5 = 5 ∧ 2 < bCount 5 ∧
    bCount 6 = 15 ∧ 2 < bCount 6 ∧
    bCount 7 = 54 ∧ 8 < bCount 7 ∧
    bCount 8 = 235 ∧ 8 < bCount 8 := by
  decide

#print axioms row_product_telescope
#print axioms spp_ratio_factor_ge_one
#print axioms spp_ratio_first_factor_lb
#print axioms spp_difference_zero_loss_lb
#print axioms inflection_polynomial_identity
#print axioms alpha_star_derivative_linear_cancel
#print axioms I_one_third_beats_275_pct_thm21
#print axioms alpha_star_lower_bracket_370
#print axioms alpha_star_upper_bracket_13_35
#print axioms robbins_beats_520_pct_thm21_upper
#print axioms interval_ratio_lt_250_pct
#print axioms checkerboard_q2_monotone_and_zero_triple
#print axioms checkerboard_q2_optimal_modulus
#print axioms checkerboard_free_bit_count
#print axioms archimedean_power_filtration_sandwich
#print axioms archimedean_lower_left_zero
#print axioms archimedean_U_compression_step
#print axioms zero_semigroup_ext_binomial_identity
#print axioms catalan_exceeds_sf_2_pow_bound
#print axioms exact_b_n_table_and_sf_dominance

end FiniteChainTnormsSharp
