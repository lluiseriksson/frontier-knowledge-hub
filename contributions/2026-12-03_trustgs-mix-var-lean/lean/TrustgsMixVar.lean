/-!
# TrustGS Per-Ray Alpha-Compositing Mixture Variance Algebraic Identity (arXiv:2612.03164)
Original paper: Teng Wang, Teng Yan, Zhiyuan Huang, Zhaoyu Yang, Zhenchao Qi, Bingzhuo Zhong,
*TrustGS: Trustworthy 3D Gaussian Splatting via Uncertainty-Modulated Rendering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal weighted ensemble-variance identity proving for any unnormalized ray weights `(w1, w2)` and Gaussian color hypotheses `(c1, c2)`, the cleared-denominator mixture variance `(w1 + w2) * (w1 * c1^2 + w2 * c2^2) - (w1 * c1 + w2 * c2)^2` equals exact pairwise disagreement `w1 * w2 * (c1 - c2)^2`:
2. Zero-axiom `[]` `(3, 7, 4, 1)` TrustGS mixture-variance kernel.
-/

theorem trustgs_mixture_variance_eq (w1 w2 c1 c2 : Int) :
    (w1 + w2) * (w1 * (c1 * c1) + w2 * (c2 * c2)) - (w1 * c1 + w2 * c2) * (w1 * c1 + w2 * c2) =
    w1 * w2 * ((c1 - c2) * (c1 - c2)) := by
  have hL : (w1 + w2) * (w1 * (c1 * c1) + w2 * (c2 * c2)) =
      w1 * w1 * (c1 * c1) + w1 * w2 * (c2 * c2) + w2 * w1 * (c1 * c1) + w2 * w2 * (c2 * c2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    simp only [Int.mul_assoc, Int.add_assoc]
  have hR : (w1 * c1 + w2 * c2) * (w1 * c1 + w2 * c2) =
      w1 * w1 * (c1 * c1) + 2 * (w1 * w2 * (c1 * c2)) + w2 * w2 * (c2 * c2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : (w1 * c1) * (w1 * c1) = w1 * w1 * (c1 * c1) := by
      simp only [Int.mul_assoc]
      rw [Int.mul_left_comm c1 w1 c1]
    have t2 : (w1 * c1) * (w2 * c2) = w1 * w2 * (c1 * c2) := by
      simp only [Int.mul_assoc]
      rw [Int.mul_left_comm c1 w2 c2]
    have t3 : (w2 * c2) * (w1 * c1) = w1 * w2 * (c1 * c2) := by
      rw [Int.mul_comm (w2 * c2) (w1 * c1), t2]
    have t4 : (w2 * c2) * (w2 * c2) = w2 * w2 * (c2 * c2) := by
      simp only [Int.mul_assoc]
      rw [Int.mul_left_comm c2 w2 c2]
    rw [t1, t2, t3, t4]
    omega
  have hRHS : w1 * w2 * ((c1 - c2) * (c1 - c2)) =
      w1 * w2 * (c1 * c1) - 2 * (w1 * w2 * (c1 * c2)) + w1 * w2 * (c2 * c2) := by
    have hsq : (c1 - c2) * (c1 - c2) = c1 * c1 - 2 * (c1 * c2) + c2 * c2 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm c2 c1]
      omega
    rw [hsq, Int.mul_add, Int.mul_sub]
    have h2 : w1 * w2 * (2 * (c1 * c2)) = 2 * (w1 * w2 * (c1 * c2)) := by
      rw [Int.mul_left_comm (w1 * w2) 2 (c1 * c2)]
    rw [h2]
  have hw : w2 * w1 * (c1 * c1) = w1 * w2 * (c1 * c1) := by
    rw [Int.mul_comm w2 w1]
  rw [hL, hR, hRHS, hw]
  omega

theorem trustgs_kernel :
    ((3 + 7) * (3 * (4 * 4) + 7 * (1 * 1)) - (3 * 4 + 7 * 1) * (3 * 4 + 7 * 1) : Int) =
    3 * 7 * ((4 - 1) * (4 - 1)) := by
  rfl

#print axioms trustgs_mixture_variance_eq
#print axioms trustgs_kernel
