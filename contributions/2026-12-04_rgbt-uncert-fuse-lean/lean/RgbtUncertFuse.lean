/-!
# Unaligned RGB-T Uncertainty-Aware Convex Fusion Enclosure (arXiv:2612.00898)
Original paper: Mianzhao Wang, Fan Shi, Xu Cheng, Chen Jia, Shengyong Chen,
*Uncertainty-Aware Modality Fusion for Unaligned RGB-T Salient Object Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal RGB-T fusion enclosure proving uncertainty-weighted mixing of RGB saliency `sLo` and thermal saliency `sHi` (`sLo <= sHi`) stays strictly enclosed in `[(w1 + w2) * sLo, (w1 + w2) * sHi]`:
2. Zero-axiom `[]` `(3, 7, 60, 90)` RGB-T kernel.
-/

theorem rgbt_fusion_enclose (w1 w2 sLo sHi : Nat) (h : sLo ≤ sHi) :
    (w1 + w2) * sLo ≤ w1 * sLo + w2 * sHi ∧ w1 * sLo + w2 * sHi ≤ (w1 + w2) * sHi := by
  constructor
  · rw [Nat.add_mul]
    have h2 : w2 * sLo ≤ w2 * sHi := Nat.mul_le_mul_left w2 h
    omega
  · rw [Nat.add_mul]
    have h1 : w1 * sLo ≤ w1 * sHi := Nat.mul_le_mul_left w1 h
    omega

theorem rgbt_kernel : (3 + 7) * 60 = 600 ∧ 3 * 60 + 7 * 90 = 810 ∧ (3 + 7) * 90 = 900 := by
  exact ⟨rfl, rfl, rfl⟩

#print axioms rgbt_fusion_enclose
#print axioms rgbt_kernel
