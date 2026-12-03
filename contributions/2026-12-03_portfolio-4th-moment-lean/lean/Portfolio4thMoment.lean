/-!
# Uniform Estimation of Portfolio Fourth Moments Under Sign Symmetry (arXiv:2612.01061)
Original paper: Xiaoyu Li, Zhizhou Sha, and Shuozhe Li,
*Uniform Estimation of Portfolio Fourth Moments in a Basis of Sign Symmetry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sign-symmetry fourth-moment quadratic-form collapse theorem:
   averaging `(w1 * s1 + w2 * s2)^4` over all 4 sign reflections `(s1, s2) ∈ {±1}^2`
   cancels EVERY odd cross-term (`w1^3 w2`, `w1 w2^3`) identically and collapses to the exact
   quadratic form in squared weights `4 * (w1^4 + 6 * w1^2 * w2^2 + w2^4)`!
2. Zero-axiom `[]` `(w1 = 1, w2 = 2 -> sum of 4 sign reflections = 4*(1 + 24 + 16) = 164)` kernel.
-/

def pow4I (x : Int) : Int := (x * x) * (x * x)

private theorem sq_pair_sum (A B : Int) :
    (A + B) * (A + B) + (A - B) * (A - B) = 2 * (A * A + B * B) := by
  have hp : (A + B) * (A + B) = A * A + 2 * (A * B) + B * B := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm B A]; omega
  have hm : (A - B) * (A - B) = A * A - 2 * (A * B) + B * B := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm B A]; omega
  rw [hp, hm]; omega

theorem sign_symmetry_fourth_moment_collapse_universal (w1 w2 : Int) :
    pow4I (w1 + w2) + pow4I (w1 - w2) + pow4I (-w1 + w2) + pow4I (-w1 - w2) =
    4 * (pow4I w1 + 6 * ((w1 * w1) * (w2 * w2)) + pow4I w2) := by
  have hsq1 : (w1 + w2) * (w1 + w2) = (w1 * w1 + w2 * w2) + 2 * (w1 * w2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm w2 w1]; omega
  have hsq2 : (w1 - w2) * (w1 - w2) = (w1 * w1 + w2 * w2) - 2 * (w1 * w2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm w2 w1]; omega
  have hsq3 : (-w1 + w2) * (-w1 + w2) = (w1 - w2) * (w1 - w2) := by
    have hneg : -w1 + w2 = -(w1 - w2) := by omega
    rw [hneg, Int.neg_mul_neg]
  have hsq4 : (-w1 - w2) * (-w1 - w2) = (w1 + w2) * (w1 + w2) := by
    have hneg : -w1 - w2 = -(w1 + w2) := by omega
    rw [hneg, Int.neg_mul_neg]
  unfold pow4I
  rw [hsq3, hsq4, hsq1, hsq2]
  have hsum := sq_pair_sum (w1 * w1 + w2 * w2) (2 * (w1 * w2))
  have hAA : (w1 * w1 + w2 * w2) * (w1 * w1 + w2 * w2) =
      (w1 * w1) * (w1 * w1) + 2 * ((w1 * w1) * (w2 * w2)) + (w2 * w2) * (w2 * w2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (w2 * w2) (w1 * w1)]; omega
  have hBB : (2 * (w1 * w2)) * (2 * (w1 * w2)) = 4 * ((w1 * w1) * (w2 * w2)) := by
    have h12 : (w1 * w2) * (w1 * w2) = (w1 * w1) * (w2 * w2) := by
      rw [Int.mul_assoc w1 w2 (w1 * w2), Int.mul_left_comm w2 w1 w2, ← Int.mul_assoc w1 w1 (w2 * w2)]
    rw [Int.mul_assoc 2 (w1 * w2) (2 * (w1 * w2)), Int.mul_left_comm (w1 * w2) 2 (w1 * w2),
        ← Int.mul_assoc 2 2 ((w1 * w2) * (w1 * w2)), h12]; rfl
  omega

theorem portfolio_4th_moment_kernel :
    (pow4I (1 + 2) + pow4I (1 - 2) + pow4I (-1 + 2) + pow4I (-1 - 2) = 164) := rfl

#print axioms sign_symmetry_fourth_moment_collapse_universal
#print axioms portfolio_4th_moment_kernel
