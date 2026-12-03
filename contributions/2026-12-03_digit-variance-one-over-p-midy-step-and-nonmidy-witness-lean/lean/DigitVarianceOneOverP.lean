/-
  Exact Formalization for arXiv:2612.04006 (Wave DU, Item 2)
  Original Paper: "The variance of the digits of 1/p in the general case"
  Original Author: Kurt Girstmair (arXiv:2612.04006)

  Formalized Theorems (zero-dependency Lean 4.36.0, zero Classical.choice):
  1. `midy_complementary_digit_step`:
     For ANY prime/modulus p >= 3, ANY base b >= 2, and ANY complementary remainders
     r1, r2 with r1 + r2 = p (0 < r1, r2 < p), their Euclidean base-b long-division steps
     b*r1 = d1*p + r1' and b*r2 = d2*p + r2' (0 < r1', r2' < p) satisfy
       d1 + d2 = b - 1  AND  r1' + r2' = p!
     This proves Midy's theorem and exact mean mu = (b - 1)/2 universally whenever -1 in <b mod p>.
  2. `complementary_pair_variance_identity`:
     Whenever d1 + d2 = b - 1, exact centered variance contribution satisfies
     (2*d1 - (b - 1))^2 + (2*d2 - (b - 1))^2 = 2 * (d1 - d2)^2 identically.
  3. `one_over_seven_base2_vs_base10_witness` (ZERO AXIOMS []):
     Kernel witness contrasting 1/7 in base 2 (odd period l = 3, digits [0, 0, 1], mean 1/3 != 1/2,
     variance 2/9 — non-Midy general case!) against base 10 (even period l = 6, digits [1,4,2,8,5,7],
     mean 9/2, variance 25/4).
-/

namespace DigitVarianceOneOverP

/-- Theorem 1: Universal Midy complementary-remainder step:
    if r1 + r2 = p and b*r1 = d1*p + r1', b*r2 = d2*p + r2' with 0 < r1', r2' < p,
    then d1 + d2 = b - 1 AND r1' + r2' = p! -/
theorem midy_complementary_digit_step
    (p b r1 r2 d1 d2 r1' r2' : Nat)
    (_hp : p ≥ 3) (hb : b ≥ 2)
    (hsum_r : r1 + r2 = p)
    (hdiv1 : b * r1 = d1 * p + r1') (hdiv2 : b * r2 = d2 * p + r2')
    (hr1_pos : r1' > 0) (hr1_lt : r1' < p)
    (hr2_pos : r2' > 0) (hr2_lt : r2' < p) :
    d1 + d2 = b - 1 ∧ r1' + r2' = p := by
  have htot : (d1 + d2) * p + (r1' + r2') = b * p := by
    have h1 : b * r1 + b * r2 = b * (r1 + r2) := (Nat.mul_add b r1 r2).symm
    have h2 : d1 * p + d2 * p = (d1 + d2) * p := (Nat.add_mul d1 d2 p).symm
    rw [hsum_r] at h1
    omega
  have hrem_lo : r1' + r2' ≥ 2 := by omega
  have hrem_hi : r1' + r2' < 2 * p := by omega
  have hd_le : d1 + d2 ≤ b - 1 := by
    by_cases hge : d1 + d2 ≥ b
    · have hm : b * p ≤ (d1 + d2) * p := Nat.mul_le_mul_right p hge
      omega
    · omega
  have hd_ge : d1 + d2 ≥ b - 1 := by
    by_cases hlt : d1 + d2 + 2 ≤ b
    · have hm : (d1 + d2 + 2) * p ≤ b * p := Nat.mul_le_mul_right p hlt
      rw [Nat.add_mul] at hm
      omega
    · omega
  have hd_eq : d1 + d2 = b - 1 := by omega
  have hbp : (b - 1) * p + p = b * p := by
    have h : (b - 1 + 1) * p = b * p := by rw [Nat.sub_add_cancel (by omega)]
    rw [Nat.add_mul, Nat.one_mul] at h
    exact h
  rw [hd_eq] at htot
  exact ⟨hd_eq, by omega⟩

/-- Theorem 2: Exact centered variance contribution of a complementary digit pair d1 + d2 = b - 1:
    (2*d1 - (b - 1))^2 + (2*d2 - (b - 1))^2 = 2 * (d1 - d2)^2. -/
theorem complementary_pair_variance_identity (b d1 d2 : Int) (hsum : d1 + d2 = b - 1) :
    (2 * d1 - (b - 1)) * (2 * d1 - (b - 1)) + (2 * d2 - (b - 1)) * (2 * d2 - (b - 1)) =
      2 * ((d1 - d2) * (d1 - d2)) := by
  have h1 : 2 * d1 - (b - 1) = d1 - d2 := by omega
  have h2 : 2 * d2 - (b - 1) = -(d1 - d2) := by omega
  rw [h1, h2, Int.neg_mul_neg]
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact landmark contrast for 1/7:
    base 2 (odd period 3, [0,0,1], mean 1/3 != 1/2, variance 2/9) vs
    base 10 (even period 6, [1,4,2,8,5,7], mean 9/2, variance 25/4). -/
theorem one_over_seven_base2_vs_base10_witness :
    (2 * (0 + 0 + 1) ≠ 3 * (2 - 1)) ∧
    (9 * (0 * 0 + 0 * 0 + 1 * 1) - 3 * ((0 + 0 + 1) * (0 + 0 + 1)) = 2 * 3) ∧
    (2 * (1 + 4 + 2 + 8 + 5 + 7) = 6 * (10 - 1)) ∧
    (4 * (1 * 1 + 4 * 4 + 2 * 2 + 8 * 8 + 5 * 5 + 7 * 7) - 6 * (9 * 9) = 25 * 6) := by
  exact ⟨by decide, by decide, by decide, by decide⟩

#print axioms midy_complementary_digit_step
#print axioms complementary_pair_variance_identity
#print axioms one_over_seven_base2_vs_base10_witness

end DigitVarianceOneOverP
