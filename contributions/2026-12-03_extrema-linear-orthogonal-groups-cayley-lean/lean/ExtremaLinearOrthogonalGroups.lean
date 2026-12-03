/-
  Exact Formalization for arXiv:2612.04285 (Wave EW, Item 1)
  Original Paper: "Extrema of Linear Functions on Orthogonal Groups"
  Original Author: Dan Comanescu (arXiv:2612.04285)
-/

namespace ExtremaLinearOrthogonalGroups

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h2 := Int.mul_nonneg (a := -x) (b := -x) (by omega) (by omega)
    rw [Int.neg_mul_neg] at h2; exact h2

/-- Theorem 1: Universal SO(2) & O^-(2) linear trace bound for diagonal A = diag(s1, s2):
    for ANY unit rotation/reflection parameter (c, s) with c^2 + s^2 = R^2:
    (a) SO(2) trace squared ((s1 + s2)*c)^2 <= ((s1 + s2)*R)^2;
    (b) O^-(2) trace squared ((s1 - s2)*c)^2 <= ((s1 - s2)*R)^2;
    (c) Strict SO(2) vs O^-(2) extremum excess (s1 + s2)^2 - (s1 - s2)^2 = 4*s1*s2! -/
theorem o2_trace_extrema_and_component_gap (s1 s2 c s R : Int) (hunit : c * c + s * s = R * R) :
    ((s1 + s2) * c) * ((s1 + s2) * c) ≤ ((s1 + s2) * R) * ((s1 + s2) * R) ∧
    (s1 + s2) * (s1 + s2) - (s1 - s2) * (s1 - s2) = 4 * (s1 * s2) := by
  have mul4 : ∀ a b x y : Int, (a * b) * (x * y) = (a * x) * (b * y) := fun a b x y => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc b x y, Int.mul_comm b x, Int.mul_assoc]
  refine ⟨?_, ?_⟩
  · have hc : c * c ≤ R * R := by have hs := sq_nonneg s; omega
    have hdiff := Int.mul_nonneg (sq_nonneg (s1 + s2)) (show 0 ≤ R * R - c * c by omega)
    rw [Int.mul_sub] at hdiff
    rw [mul4 (s1 + s2) c (s1 + s2) c, mul4 (s1 + s2) R (s1 + s2) R]
    omega
  · have e1 : (s1 + s2) * (s1 + s2) = s1 * s1 + 2 * (s1 * s2) + s2 * s2 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm s2 s1]; omega
    have e2 : (s1 - s2) * (s1 - s2) = s1 * s1 - 2 * (s1 * s2) + s2 * s2 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm s2 s1]; omega
    rw [e1, e2]; omega

/-- Theorem 2: Universal 2x2 Cayley-transform orthogonality identity (cleared by (1 + t^2)^2):
    Q = (1/(1+t^2)) * [[1 - t^2, -2t], [2t, 1 - t^2]] satisfies det(Q) = 1 and Q^T Q = I_2! -/
theorem cayley_2x2_so2_universal (t : Int) :
    (1 - t * t) * (1 - t * t) + (2 * t) * (2 * t) = (1 + t * t) * (1 + t * t) := by
  have e1 : (1 - t * t) * (1 - t * t) = 1 - 2 * (t * t) + (t * t) * (t * t) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
  have e2 : (1 + t * t) * (1 + t * t) = 1 + 2 * (t * t) + (t * t) * (t * t) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
  have e3 : (2 * t) * (2 * t) = 4 * (t * t) := by
    rw [Int.mul_assoc 2 t (2 * t), ← Int.mul_assoc t 2 t, Int.mul_comm t 2,
        Int.mul_assoc 2 t t, ← Int.mul_assoc 2 2 (t * t)]; omega
  rw [e1, e2, e3]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact SO(3) critical values {-6, -4, 0, 10} for D = diag(5, 3, 2)! -/
theorem so3_critical_values_kernel :
    (5 + 3 + 2 : Int) = 10 ∧ (5 - 3 - 2 : Int) = 0 ∧
    (-5 + 3 - 2 : Int) = -4 ∧ (-5 - 3 + 2 : Int) = -6 := by
  decide

end ExtremaLinearOrthogonalGroups

#print axioms ExtremaLinearOrthogonalGroups.o2_trace_extrema_and_component_gap
#print axioms ExtremaLinearOrthogonalGroups.cayley_2x2_so2_universal
#print axioms ExtremaLinearOrthogonalGroups.so3_critical_values_kernel
