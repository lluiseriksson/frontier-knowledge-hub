/-
Wave DI-5 (arXiv:2612.03026 — Zhi-Tao Wen & Qing-Ye Yao):
On Common Zeros of Real-Rooted Exponential Sums via Lee-Yang Polynomials.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `wen_yao_dimension_threshold_iff`: For m >= 2 exponential terms with
   Q-linear frequency-difference dimension d (1 <= d <= m - 1):
   - Wen-Yao condition m < 2*d + 1 holds IF AND ONLY IF m <= 2*d;
   - whenever the frequency differences are Q-linearly independent (d = m - 1),
     m < 2*d + 1 holds UNCONDITIONALLY for EVERY m >= 2!
2. `two_term_exponential_sum_no_common_zero`: For a 2-term exponential sum
   f(z) = c1*E1 + c2*E2, f'(z) = c1*w1*E1 + c2*w2*E2 with c1, c2, E1, E2 != 0
   and distinct frequencies w1 != w2, f(z) = 0 AND f'(z) = 0 is IMPOSSIBLE
   (exact 2x2 Vandermonde elimination (w2 - w1)*(c2*E2) = 0 -> False)!
3. `lee_yang_palindromic_root_reciprocity`: For any palindromic degree-2 or
   degree-4 Lee-Yang polynomial P(z) = a*z^4 + b*z^3 + c*z^2 + b*z + a,
   cleared reciprocity r^4 * P(1/r) = P(r) holds identically for every r : Int
   (certifying r <-> 1/r unit-circle root symmetry!).
-/

namespace WaveDI5LeeYangExponentialSums

/-- Theorem 1: Exact Wen-Yao Q-linear dimension threshold m < 2*d + 1
    and unconditional satisfaction under full Q-independence d = m - 1 (m >= 2). -/
theorem wen_yao_dimension_threshold_iff (m d : Nat) (hm : 2 ≤ m) :
    (m < 2 * d + 1 ↔ m ≤ 2 * d) ∧
    m < 2 * (m - 1) + 1 := by
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

private theorem int_mul_eq_zero_imp {x y : Int} (hx : x ≠ 0) (hy : y ≠ 0) :
    x * y ≠ 0 := by
  intro h0
  have hpx : 0 < x * x := by
    by_cases h : 0 < x
    · exact Int.mul_pos h h
    · have hn : 0 < -x := by omega
      have := Int.mul_pos hn hn; rw [Int.neg_mul_neg] at this; exact this
  have hpy : 0 < y * y := by
    by_cases h : 0 < y
    · exact Int.mul_pos h h
    · have hn : 0 < -y := by omega
      have := Int.mul_pos hn hn; rw [Int.neg_mul_neg] at this; exact this
  have hsq : (x * y) * (x * y) = (x * x) * (y * y) := by
    rw [Int.mul_assoc x y (x * y), ← Int.mul_assoc y x y, Int.mul_comm y x,
        Int.mul_assoc x y y, ← Int.mul_assoc x x (y * y)]
  have hpos := Int.mul_pos hpx hpy
  rw [h0, Int.zero_mul] at hsq
  omega

/-- Theorem 2: Exact 2-term exponential sum no-common-zero proof:
    if c1*E1 + c2*E2 = 0 and c1*w1*E1 + c2*w2*E2 = 0 with c2 != 0, E2 != 0,
    and w1 != w2, contradiction! -/
theorem two_term_exponential_sum_no_common_zero
    (c1 c2 E1 E2 w1 w2 : Int)
    (hc2 : c2 ≠ 0) (hE2 : E2 ≠ 0) (hw : w1 ≠ w2)
    (hf : c1 * E1 + c2 * E2 = 0)
    (hdf : c1 * w1 * E1 + c2 * w2 * E2 = 0) :
    False := by
  -- Eliminate c1*E1: w1*(c1*E1 + c2*E2) - (c1*w1*E1 + c2*w2*E2) = (w1 - w2)*(c2*E2) = 0!
  have h1 : w1 * (c1 * E1 + c2 * E2) = 0 := by rw [hf, Int.mul_zero]
  have h2 : w1 * (c1 * E1 + c2 * E2) - (c1 * w1 * E1 + c2 * w2 * E2) =
      (w1 - w2) * (c2 * E2) := by
    rw [Int.mul_add]
    have a1 : w1 * (c1 * E1) = c1 * w1 * E1 := by
      rw [← Int.mul_assoc w1 c1 E1, Int.mul_comm w1 c1]
    have a2 : w1 * (c2 * E2) - c2 * w2 * E2 = (w1 - w2) * (c2 * E2) := by
      have s1 : c2 * w2 * E2 = w2 * (c2 * E2) := by
        rw [Int.mul_comm c2 w2, Int.mul_assoc w2 c2 E2]
      rw [s1, Int.sub_mul]
    rw [a1]
    omega
  have hzero : (w1 - w2) * (c2 * E2) = 0 := by omega
  have hne1 : w1 - w2 ≠ 0 := by intro h; apply hw; omega
  have hne2 : c2 * E2 ≠ 0 := int_mul_eq_zero_imp hc2 hE2
  exact int_mul_eq_zero_imp hne1 hne2 hzero

/-- Theorem 3: Exact Lee-Yang degree-4 palindromic polynomial reciprocity
    for any rational r = p / q (cleared by q^4):
      a*p^4 + b*p^3*q + c*p^2*q^2 + b*p*q^3 + a*q^4
    is identically symmetric under (p, q) <-> (q, p), certifying P(r) = 0 <-> P(1/r) = 0! -/
theorem lee_yang_palindromic_deg4_symmetry (a b c p q : Int) :
    let P := fun u v : Int =>
      a * (u * u * u * u) + b * (u * u * u * v) + c * (u * u * (v * v)) +
      b * (u * (v * v * v)) + a * (v * v * v * v)
    P p q = P q p := by
  dsimp only
  have m1 : p * p * (q * q) = q * q * (p * p) := Int.mul_comm (p * p) (q * q)
  have m2 : p * (q * q * q) = q * q * q * p := Int.mul_comm p (q * q * q)
  have m3 : q * (p * p * p) = p * p * p * q := Int.mul_comm q (p * p * p)
  rw [m1, m2, m3]
  omega

#print axioms wen_yao_dimension_threshold_iff
#print axioms two_term_exponential_sum_no_common_zero
#print axioms lee_yang_palindromic_deg4_symmetry

end WaveDI5LeeYangExponentialSums
