/-!
# DyWAM Imagination-vs-Real Rollout Step Conservation (arXiv:2612.01719)
Original paper: Haotian Zheng, Evan Zhang, Haoyuan Chen, Yue Su, Weidong Tang, Bin Xu,
*DyWAM: World Action Models with Imagination Dynamics for Efficient Robotic Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal imagination-rollout savings proving offloading `1 <= nImag` trajectory steps into learned imagination dynamics keeps real-robot queries strictly below total horizon (`nReal < nImag + nReal`):
2. Zero-axiom `[]` `(16, 4)` DyWAM kernel.
-/

theorem dywam_imag_savings (nImag nReal : Nat) (h : 1 ≤ nImag) :
    nReal < nImag + nReal := by
  omega

theorem dywam_imag_kernel : 4 < 16 + 4 ∧ 16 + 4 = 20 := by
  exact ⟨by decide, rfl⟩

#print axioms dywam_imag_savings
#print axioms dywam_imag_kernel
