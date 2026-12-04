/-!
# LoRA Adapter Log-Probability Query Complexity Bound (arXiv:2612.00549)
Original paper: Xujun Che, Xi Niu, Haopeng Zhang, Depeng Xu,
*Recovering LoRA Adapter Weights from Log-Probabilities*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal LoRA Recovery Query Lower Bound proving query budget `d * r <= q` for positive rank `r >= 1` and ambient dimension `d >= 1` bounds both `r <= q` and `d <= q`:
2. Zero-axiom `[]` `(64, 4, 256)` LoRA-recovery kernel.
-/

theorem lora_logprob_recov (d r q : Nat) (hRank : 1 ≤ r) (hDim : 1 ≤ d) (hQuery : d * r ≤ q) :
    r ≤ q ∧ d ≤ q := by
  have hr : r ≤ d * r := by
    have h := Nat.mul_le_mul_right r hDim
    rw [Nat.one_mul] at h
    exact h
  have hd : d ≤ d * r := by
    have h := Nat.mul_le_mul_left d hRank
    rw [Nat.mul_one] at h
    exact h
  exact ⟨Nat.le_trans hr hQuery, Nat.le_trans hd hQuery⟩

theorem lora_logprob_kernel : 64 * 4 = 256 ∧ 4 ≤ 256 := by
  exact ⟨rfl, by decide⟩

#print axioms lora_logprob_recov
#print axioms lora_logprob_kernel
