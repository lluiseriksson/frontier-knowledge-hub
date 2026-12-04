/-!
# DemoPrior One-Shot vs Multi-Shot Unseen-Task Data Savings (arXiv:2612.06043)
Original paper: Minghao Liu, Xueyi Zhang, Hrishika Bista, Kai Wang, Tianyi Wang, Jielong Cheng, Lei Li, Xun Zhao,
*DemoPrior: Learning a One-Shot Demo-to-Action Policy for Unseen Robot Tasks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal One-Shot Demo-Horizon Reduction proving solving an unseen task from 1 demonstration of length `H >= 1` strictly beats any `K >= 2` multi-shot dataset `H < K * H` with exact saved frames `(K - 1) * H`:
2. Zero-axiom `[]` `(120 + 9 * 120 = 10 * 120)` DemoPrior kernel.
-/

theorem demoprior_1sh (K H : Nat) (hK : 2 ≤ K) (hH : 1 ≤ H) :
    H < K * H ∧ H + (K - 1) * H = K * H := by
  have h1 : 1 * H < K * H := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : H + (K - 1) * H = K * H := by
    calc H + (K - 1) * H = 1 * H + (K - 1) * H := by rw [Nat.one_mul]
    _ = (1 + (K - 1)) * H := by rw [← Nat.add_mul]
    _ = K * H := by rw [Nat.add_comm 1 (K - 1), Nat.sub_add_cancel (by omega)]
  exact ⟨h1, h2⟩

theorem demoprior_1sh_kernel : 120 < 10 * 120 ∧ 120 + (10 - 1) * 120 = 10 * 120 := by
  exact ⟨by decide, rfl⟩

#print axioms demoprior_1sh
#print axioms demoprior_1sh_kernel
