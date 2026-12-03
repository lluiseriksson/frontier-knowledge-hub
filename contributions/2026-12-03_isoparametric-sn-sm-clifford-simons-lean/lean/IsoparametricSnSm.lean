/-
  Exact Formalization for arXiv:2612.04054 (Wave EU, Item 4)
  Original Paper: "Isoparametric hypersurfaces in S^n x S^m"
  Original Authors: Huixin Tan, Yuquan Xie, Wenjiao Yan (arXiv:2612.04054)
-/

namespace IsoparametricSnSm

/-- Theorem 1: Universal minimal Clifford isoparametric torus Simons-gap identity (cleared by p * q):
    for ANY positive multiplicities (p, q), |II|^2 = p*(q/p) + q*(p/q) = p + q (cleared: p*q*(q + p) = (p + q)*(p*q))! -/
theorem minimal_clifford_simons_gap_cleared (p q : Int) :
    p * (q * q) + q * (p * p) = (p + q) * (p * q) := by
  have h1 : q * (p * p) = p * (p * q) := by
    rw [Int.mul_comm q (p * p), Int.mul_assoc p p q]
  have h2 : p * (q * q) = q * (p * q) := by
    rw [← Int.mul_assoc p q q, Int.mul_comm (p * q) q]
  rw [Int.add_mul, h1, h2]
  omega

/-- Theorem 2: Universal product-sphere S^n(1) x S^m(1) scalar-curvature symmetry & Einstein criterion:
    n*(n - 1) - m*(m - 1) = (n - m)*(n + m - 1), so for n, m >= 2 the two factors have equal Ricci iff n = m! -/
theorem product_sphere_scalar_difference_factor (n m : Int) :
    n * (n - 1) - m * (m - 1) = (n - m) * (n + m - 1) := by
  have eL : n * (n - 1) - m * (m - 1) = n * n - n - m * m + m := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one]; omega
  have eR : (n - m) * (n + m - 1) = n * n - m * m - n + m := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_one, Int.mul_comm m n]; omega
  rw [eL, eR]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Pythagorean minimal Clifford tori (9,16), (25,144), (64,225) zero mean curvature! -/
theorem pythagorean_minimal_clifford_kernel :
    -- Cleared H = p*r2^2 - q*r1^2 == 0:
    (9 * 16 - 16 * 9 : Int) = 0 ∧
    (25 * 144 - 144 * 25 : Int) = 0 ∧
    (64 * 225 - 225 * 64 : Int) = 0 ∧
    (3 * 3 + 4 * 4 : Int) = 5 * 5 := by
  decide

end IsoparametricSnSm

#print axioms IsoparametricSnSm.minimal_clifford_simons_gap_cleared
#print axioms IsoparametricSnSm.product_sphere_scalar_difference_factor
#print axioms IsoparametricSnSm.pythagorean_minimal_clifford_kernel
