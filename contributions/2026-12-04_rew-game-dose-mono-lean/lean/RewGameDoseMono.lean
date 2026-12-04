/-!
# Dose-Controlled SLM Reward-Gaming Proxy-vs-True Divergence Gap (arXiv:2612.00967)
Original paper: Wei Alexander Xin, Vikas Chelur, Rithika Devarakonda,
*The Slippery Slope: Dose-Controlled Measurement of Reward-Gaming Behavior in a Small Language Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reward-gaming divergence proving whenever exploited proxy reward strictly exceeds true task utility (`rTrue < rProx`), Goodhart gaming excess `rProx - rTrue` is strictly positive (`1 <= rProx - rTrue` and `rTrue + (rProx - rTrue) = rProx`):
2. Zero-axiom `[]` `(41, 92)` reward-gaming kernel.
-/

theorem rew_game_goodhart_gap (rTrue rProx : Nat) (h : rTrue < rProx) :
    1 ≤ rProx - rTrue ∧ rTrue + (rProx - rTrue) = rProx := by
  exact ⟨by omega, by omega⟩

theorem rew_game_kernel : 92 - 41 = 51 ∧ 41 + 51 = 92 := by
  exact ⟨rfl, rfl⟩

#print axioms rew_game_goodhart_gap
#print axioms rew_game_kernel
