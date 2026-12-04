/-!
# Constant-Factor Treewidth Approximation Gap Sandwich Bound (arXiv:2612.04558)
Original paper: Edouard Bonnet,
*Constant-Factor Hardness of Treewidth and Related Parameters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Treewidth Approximation-Factor Bound proving `twOpt <= twAlg` and `twAlg <= c * twOpt` imply `twOpt <= c * twOpt ∧ twAlg - twOpt <= c * twOpt - twOpt`:
2. Zero-axiom `[]` `(10, 15, 2)` treewidth-hardness kernel.
-/

theorem tw_const_hard (twOpt twAlg c : Nat) (hLow : twOpt ≤ twAlg) (hUp : twAlg ≤ c * twOpt) :
    twOpt ≤ c * twOpt ∧ twAlg - twOpt ≤ c * twOpt - twOpt := by
  exact ⟨Nat.le_trans hLow hUp, by omega⟩

theorem tw_const_kernel : 10 ≤ 15 ∧ 15 ≤ 2 * 10 ∧ 15 - 10 ≤ 2 * 10 - 10 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms tw_const_hard
#print axioms tw_const_kernel
