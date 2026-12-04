/-!
# ICE Shared Input-Corrector Multi-Model Parameter Savings (arXiv:2612.05649)
Original paper: Xintao Pang, Wei Li, Sihan Huang, Ting Qiu, Luyi Han, Yue Sun, Cheng Lu, Aaron Fenster, Chan-Tong Lam, Tao Tan,
*ICE: One Input Corrector for Many Frozen Models Across Unseen Domains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shared-Corrector Amortization proving one input corrector `pC >= 1` serving `M >= 2` frozen models strictly saves `(M - 1) * pC` parameters relative to `M` separate correctors `pC < M * pC`:
2. Zero-axiom `[]` `(100 + 4 * 100 = 5 * 100, 100 < 500)` ICE kernel.
-/

theorem ice_input_corr (M pC : Nat) (hM : 2 ≤ M) (hP : 1 ≤ pC) :
    pC < M * pC ∧ pC + (M - 1) * pC = M * pC := by
  have h1 : 1 * pC < M * pC := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : pC + (M - 1) * pC = M * pC := by
    calc pC + (M - 1) * pC = 1 * pC + (M - 1) * pC := by rw [Nat.one_mul]
    _ = (1 + (M - 1)) * pC := by rw [← Nat.add_mul]
    _ = M * pC := by rw [Nat.add_comm 1 (M - 1), Nat.sub_add_cancel (by omega)]
  exact ⟨h1, h2⟩

theorem ice_input_corr_kernel : 100 < 5 * 100 ∧ 100 + (5 - 1) * 100 = 5 * 100 := by
  exact ⟨by decide, rfl⟩

#print axioms ice_input_corr
#print axioms ice_input_corr_kernel
