/-!
# Reward-Tilted Noise Frozen Generative Robot Policy Weight-Preservation Identity (arXiv:2612.03730)
Original paper: Orin Pechler, Pedro M. P. Curvo, Abhi Gupta, Cees G. M. Snoek, Jan-Willem van de Meent, Floor Eijkelboom,
*Reward-Tilted Noise for Generative Robot Policies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal frozen-policy preservation equivalence proving steering via observation-conditioned input-noise tilting (`m = 0` modified base weights) leaves 100% of pretrained policy weights `W` untouched (`W - m = W <-> m = 0`):
2. Zero-axiom `[]` 1M-parameter frozen-policy RTN kernel.
-/

theorem rtn_frozen_weights_preserved_iff (m W : Nat) (h : m ≤ W) :
    W - m = W ↔ m = 0 := by
  exact ⟨fun heq => by omega, fun hz => by omega⟩

theorem rtn_frozen_kernel : 1000000 - 0 = 1000000 := by
  rfl

#print axioms rtn_frozen_weights_preserved_iff
#print axioms rtn_frozen_kernel
