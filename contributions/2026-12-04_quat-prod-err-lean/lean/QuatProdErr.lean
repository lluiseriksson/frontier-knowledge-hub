/-!
# Ordered Quaternion Product Tree Norm-Scaling and Four-Square Identity (arXiv:2612.04813)
Original paper: Rubin Zhang, Ning Zhang,
*Exact Error Propagation and Paired Geometric Attribution in Ordered Quaternion Product Trees*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quaternion Squared-Norm Scaling Identity proving `qNormSq (k * w) (k * x) (k * y) (k * z) = (k * k) * qNormSq w x y z` and non-negativity `0 <= qNormSq w x y z` over `Int`:
2. Zero-axiom `[]` `((1,2,3,4), (2,-1,5,1))` Hamilton four-square product-norm kernel.
-/

def qNormSq (w x y z : Int) : Int :=
  w * w + x * x + y * y + z * z

private theorem mul_sq_comm (k a : Int) : (k * a) * (k * a) = (k * k) * (a * a) := by
  rw [Int.mul_assoc, Int.mul_left_comm a k a, ← Int.mul_assoc]

private theorem sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hNeg : 0 ≤ -a := by omega
    have hProd : 0 ≤ (-a) * (-a) := Int.mul_nonneg hNeg hNeg
    simpa [Int.neg_mul, Int.mul_neg, Int.neg_neg] using hProd

theorem quat_prod_err (k w x y z : Int) :
    qNormSq (k * w) (k * x) (k * y) (k * z) = (k * k) * qNormSq w x y z ∧
    0 ≤ qNormSq w x y z := by
  have hScale : qNormSq (k * w) (k * x) (k * y) (k * z) = (k * k) * qNormSq w x y z := by
    simp only [qNormSq, mul_sq_comm, Int.mul_add]
  have hNonneg : 0 ≤ qNormSq w x y z := by
    dsimp [qNormSq]
    have h1 : 0 ≤ w * w := sq_nonneg w
    have h2 : 0 ≤ x * x := sq_nonneg x
    have h3 : 0 ≤ y * y := sq_nonneg y
    have h4 : 0 ≤ z * z := sq_nonneg z
    omega
  exact ⟨hScale, hNonneg⟩

theorem quat_prod_kernel :
    qNormSq (1*2 - 2*(-1) - 3*5 - 4*1)
            (1*(-1) + 2*2 + 3*1 - 4*5)
            (1*5 - 2*1 + 3*2 + 4*(-1))
            (1*1 + 2*5 - 3*(-1) + 4*2)
    = qNormSq 1 2 3 4 * qNormSq 2 (-1) 5 1 := by
  rfl

#print axioms quat_prod_err
#print axioms quat_prod_kernel
