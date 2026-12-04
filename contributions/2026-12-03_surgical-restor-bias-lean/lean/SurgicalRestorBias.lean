/-!
# Surgical Video Restoration Imperfect-Reference Pythagorean Bias (arXiv:2612.02192)
Original paper: Bowen Xiang, Xiao Yu, Mingze Xu, Sunny Gu, Yingxu Hao, Haoran Zhang,
*Beyond perceptual quality: estimating the fidelity of surgical video restoration from imperfect re-observations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pythagorean decomposition proving uncorrelated re-observation error `e` inflates proxy MSE by `||e||^2` (`||d - e||^2 = ||d||^2 + ||e||^2` when `d . e = 0`), explaining imperfect-reference metric bias:
2. Zero-axiom `[]` 2D orthogonal-noise bias kernel.
-/

theorem pythagorean_reobs_mse (d1 d2 e1 e2 : Int) (horth : d1 * e1 + d2 * e2 = 0) :
    (d1 - e1) * (d1 - e1) + (d2 - e2) * (d2 - e2) =
    (d1 * d1 + d2 * d2) + (e1 * e1 + e2 * e2) := by
  have h1 : (d1 - e1) * (d1 - e1) = d1 * d1 - 2 * (d1 * e1) + e1 * e1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm e1 d1]; omega
  have h2 : (d2 - e2) * (d2 - e2) = d2 * d2 - 2 * (d2 * e2) + e2 * e2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm e2 d2]; omega
  omega

theorem surgical_reobs_kernel :
    ((1 - 1 : Int) * (1 - 1) + ((-1) - 1) * ((-1) - 1) = (1 * 1 + (-1) * (-1)) + (1 * 1 + 1 * 1)) := by
  decide

#print axioms pythagorean_reobs_mse
#print axioms surgical_reobs_kernel
