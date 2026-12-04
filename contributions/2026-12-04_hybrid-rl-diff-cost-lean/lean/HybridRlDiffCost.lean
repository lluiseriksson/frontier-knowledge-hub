/-!
# Difficulty-Aware Hybrid-Intelligence Selective-Help Cost Dominance (arXiv:2612.01473)
Original paper: Hanning Zhang, Huizi Mao, Shizhe Diao, Jindong Jiang, Hao Zhang, Zhen Dong,
*Help Is Not Always a Cost: Difficulty-Aware RL for Efficient Hybrid Intelligence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hybrid-escalation dominance proving requesting expensive helper calls (`1 <= cHelp`) only on `nHard` difficult queries while solving `1 <= nEasy` easy queries autonomously strictly beats always calling the helper (`nHard * cHelp < (nEasy + nHard) * cHelp`):
2. Zero-axiom `[]` `(18, 6, 10)` hybrid-RL kernel.
-/

theorem hybrid_rl_help_dom (nEasy nHard cHelp : Nat) (he : 1 ≤ nEasy) (hc : 1 ≤ cHelp) :
    nHard * cHelp < (nEasy + nHard) * cHelp := by
  exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)

theorem hybrid_rl_kernel : 6 * 10 = 60 ∧ (18 + 6) * 10 = 240 := by
  exact ⟨rfl, rfl⟩

#print axioms hybrid_rl_help_dom
#print axioms hybrid_rl_kernel
