/-!
# CUE-VLA Adaptive Reuse & Grounded-Refinement Compute Dominance (arXiv:2612.01383)
Original paper: Yi An, Ziling Zhang, Zijue He, Jingtang Zhou, Yujia Sun, Qing Gao,
*CUE-VLA: Adaptive Reuse and Grounded Refinement for Efficient and Reliable Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal adaptive-reuse speedup proving reusing cached features on `1 <= nRe` steps at lower cost (`cRe < cFull`) strictly cuts total VLA compute (`nRe * cRe + nRef * cFull < (nRe + nRef) * cFull`):
2. Zero-axiom `[]` `(12, 4, 2, 10)` CUE-VLA kernel.
-/

theorem cuevla_reuse_dom (nRe nRef cRe cFull : Nat) (hR : 1 ≤ nRe) (hc : cRe < cFull) :
    nRe * cRe + nRef * cFull < (nRe + nRef) * cFull := by
  rw [Nat.add_mul]
  have h1 : nRe * cRe < nRe * cFull := Nat.mul_lt_mul_of_pos_left hc (by omega)
  omega

theorem cuevla_kernel : 12 * 2 + 4 * 10 = 64 ∧ (12 + 4) * 10 = 160 := by
  exact ⟨rfl, rfl⟩

#print axioms cuevla_reuse_dom
#print axioms cuevla_kernel
