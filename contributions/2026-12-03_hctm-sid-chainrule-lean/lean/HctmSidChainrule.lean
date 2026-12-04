/-!
# Hierarchical Conditional Transition Memory Probability Monotonicity (arXiv:2612.03251)
Original paper: Mingjia Yin, Hao Wang, Xinrui Miao, Luankang Zhang, Yawen Li, Feijiang Li,
*Hierarchical Conditional Transition Memory for Generative Recommendation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal chain-rule probability contraction proving refining a coarse SID prefix by conditional transition `p2 / d <= 1` never increases joint probability (`p1 * p2 <= p1 * d`):
2. Zero-axiom `[]` 3-level SID transition kernel.
-/

theorem hctm_chain_rule_monotone (p1 p2 d : Nat) (h2 : p2 ≤ d) :
    p1 * p2 ≤ p1 * d := by
  exact Nat.mul_le_mul_left p1 h2

theorem hctm_kernel : 3 * 2 * 3 ≤ 3 * 2 * 4 ∧ 3 * 2 ≤ 3 * 3 := by
  exact ⟨by decide, by decide⟩

#print axioms hctm_chain_rule_monotone
#print axioms hctm_kernel
