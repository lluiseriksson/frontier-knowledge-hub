/-!
# Stated vs Revealed Preference Personalization Squared-Error Lift Identity (arXiv:2612.01609)
Original paper: Florian A. D. Burnat,
*Does Eliciting Preferences Personalize? Stated vs Revealed LLM Attribute Priorities in Human-LLM Interaction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal personalization-lift factorization proving `(y - p)^2 - (y - d)^2 = (d - p) * (2*y - p - d)`, cleanly certifying when stated preferences beat or underperform population defaults:
2. Zero-axiom `[]` PRISM personalization kernel.
-/

theorem prism_personalization_lift_id (y p d : Int) :
    (y - p) * (y - p) - (y - d) * (y - d) = (d - p) * (2 * y - p - d) := by
  have h1 : (y - p) * (y - p) = y * y - 2 * (y * p) + p * p := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm p y]; omega
  have h2 : (y - d) * (y - d) = y * y - 2 * (y * d) + d * d := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm d y]; omega
  have h3 : (d - p) * (2 * y - p - d) =
      2 * (y * d) - 2 * (y * p) + p * p - d * d := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have t1 : d * (2 * y) = 2 * (y * d) := by rw [Int.mul_comm d (2 * y), Int.mul_assoc, Int.mul_comm y d]
    have t2 : p * (2 * y) = 2 * (y * p) := by rw [Int.mul_comm p (2 * y), Int.mul_assoc, Int.mul_comm y p]
    have t3 : d * p = p * d := Int.mul_comm d p
    omega
  omega

theorem prism_kernel : ((8 - 7) * (8 - 7) - (8 - 5) * (8 - 5) : Int) = (5 - 7) * (2 * 8 - 7 - 5) := by
  decide

#print axioms prism_personalization_lift_id
#print axioms prism_kernel
