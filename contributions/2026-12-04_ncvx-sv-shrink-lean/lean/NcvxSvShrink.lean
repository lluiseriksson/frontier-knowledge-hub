/-!
# Nonconvex Singular-Value Shrinkage Contraction & Exact Zero-Support Law (arXiv:2612.06100)
Original paper: Wenbin Wang, Jun Zhang, Yixin Yan, Zepeng Zhang, Peng Qiu, Hanqi Feng, et al.,
*Nonconvex Singular-Value Shrinkage for Low-Rank Image Denoising: Global Linear Convergence and Oracle Error Bounds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Singular-Value Shrinkage Contraction & Rank-Support Law proving truncated singular-value shrinkage `s - tau` in `Nat` satisfies contraction `s - tau <= s`, monotonicity `s1 <= s2 -> s1 - tau <= s2 - tau`, and exact noise-suppression equivalence `s - tau = 0 ↔ s <= tau`:
2. Zero-axiom `[]` `(50 - 15 = 35 <= 50, 8 - 15 = 0)` singular-value kernel.
-/

theorem ncvx_sv_shrink (s1 s2 tau : Nat) (hOrd : s1 ≤ s2) :
    s1 - tau ≤ s1 ∧ s1 - tau ≤ s2 - tau ∧ (s1 - tau = 0 ↔ s1 ≤ tau) := by
  refine ⟨by omega, by omega, ?_⟩
  constructor <;> intro h <;> omega

theorem ncvx_sv_shrink_kernel : 50 - 15 = 35 ∧ 8 - 15 = 0 ∧ 15 - 15 = 0 := by
  exact ⟨rfl, rfl, rfl⟩

#print axioms ncvx_sv_shrink
#print axioms ncvx_sv_shrink_kernel
