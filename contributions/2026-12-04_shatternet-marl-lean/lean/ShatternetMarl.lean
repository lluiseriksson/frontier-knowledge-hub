/-!
# ShatterNet Progress-Dependent MARL Parameter-Sharing Savings Bound (arXiv:2612.04531)
Original paper: William Stone, Jayanth Mani, Leo Kozachkov,
*ShatterNet: Progress-Dependent Parameter Sharing for Multi-Agent Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Partial-Sharing MARL Parameter Dominance proving sharing `pSh >= 1` trunk parameters across `nAg >= 2` agents with specialized heads `pSp` strictly beats independent networks (`pSh + nAg * pSp < nAg * (pSh + pSp)`):
2. Zero-axiom `[]` `(100, 20, 4)` ShatterNet kernel.
-/

theorem shatternet_marl (pSh pSp nAg : Nat) (hS : 1 ≤ pSh) (hN : 2 ≤ nAg) :
    pSh + nAg * pSp < nAg * (pSh + pSp) := by
  have h1 : nAg * (pSh + pSp) = nAg * pSh + nAg * pSp := Nat.mul_add nAg pSh pSp
  have h2 : 2 * pSh ≤ nAg * pSh := Nat.mul_le_mul_right pSh hN
  omega

theorem shatternet_kernel : 100 + 4 * 20 < 4 * (100 + 20) ∧ 4 * (100 + 20) = 480 := by
  exact ⟨by decide, rfl⟩

#print axioms shatternet_marl
#print axioms shatternet_kernel
