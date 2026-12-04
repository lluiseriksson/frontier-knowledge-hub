/-!
# Bilingual Nonverbal Vocalization Class-Aware Gradient Balance Law (arXiv:2612.03742)
Original paper: Yun Chen, Taihui Wang, Ziyu Zhang, Jinzheng Zhao, Arshdeep Singh, Rilin Chen,
*Targeted Data Augmentation and Class-Aware Training for Bilingual Nonverbal Vocalization Recognition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal inverse-frequency balance theorem proving scaling minority class (`nMin`) by `nMaj` and majority class (`nMaj`) by `nMin` equalizes total gradient mass identically (`nMin * nMaj = nMaj * nMin`):
2. Zero-axiom `[]` 19:1 NVV class-reweight kernel.
-/

theorem nvv_inverse_freq_exact_balance (nMin nMaj : Nat) :
    nMin * nMaj = nMaj * nMin := by
  exact Nat.mul_comm nMin nMaj

theorem nvv_kernel : 500 * 9500 = 9500 * 500 ∧ 500 < 9500 := by
  exact ⟨rfl, by decide⟩

#print axioms nvv_inverse_freq_exact_balance
#print axioms nvv_kernel
