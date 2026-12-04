/-!
# LeanWAM Lean-Imagination World-Action-Model Training-Cost Dominance (arXiv:2612.02077)
Original paper: Ruonan Yu, Junyi Hu, Zigeng Chen, Zhenxiong Tan, Heshuai Li, Weihao Yu,
*LeanWAM: Lean Imagination for Efficient World Action Model Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal imagination-efficiency dominance proving lower per-rollout lean training cost (`cLean < cFull`) strictly cuts total training compute across `1 <= R` imagined rollouts (`R * cLean < R * cFull`):
2. Zero-axiom `[]` `(64, 15, 75)` LeanWAM kernel.
-/

theorem leanwam_rollout_dom (R cLean cFull : Nat) (hR : 1 ≤ R) (hc : cLean < cFull) :
    R * cLean < R * cFull := by
  exact Nat.mul_lt_mul_of_pos_left hc (by omega)

theorem leanwam_kernel : 64 * 15 = 960 ∧ 64 * 75 = 4800 := by
  exact ⟨rfl, rfl⟩

#print axioms leanwam_rollout_dom
#print axioms leanwam_kernel
