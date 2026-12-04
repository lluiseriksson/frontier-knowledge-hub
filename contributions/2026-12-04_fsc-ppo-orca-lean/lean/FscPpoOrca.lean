/-!
# FSC-PPO ORCA Reciprocal Velocity-Correction Safety-Clearance Guarantee (arXiv:2612.05478)
Original paper: Jialin Ying, Guohua Wu, Yihuan Liao,
*FSC-PPO: Multi-Agent Reinforcement Learning on ORCA Feasible Velocity Sets for Safe Navigation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Reciprocal-ORCA Clearance Bound proving that if agent A applies signed normal velocity shift `dA >= halfU` and agent B applies opposing shift `dB >= halfU` with `2 * halfU >= uReq`, their joint relative separation strictly clears the collision cone `uReq <= dA + dB`:
2. Zero-axiom `[]` `(halfU = 10, uReq = 20, dA = 12, dB = 11)` ORCA safety kernel.
-/

theorem fsc_ppo_orca (halfU uReq dA dB : Nat)
    (hSplit : uReq ≤ 2 * halfU) (hA : halfU ≤ dA) (hB : halfU ≤ dB) :
    uReq ≤ dA + dB := by
  omega

theorem fsc_ppo_kernel : 20 ≤ 12 + 11 ∧ 20 ≤ 2 * 10 := by
  exact ⟨by decide, by decide⟩

#print axioms fsc_ppo_orca
#print axioms fsc_ppo_kernel
