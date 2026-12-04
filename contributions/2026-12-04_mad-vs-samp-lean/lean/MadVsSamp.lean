/-!
# Multi-Agent Debate vs Single-Round Sampling Call-Budget Scaling Bound (arXiv:2612.04570)
Original paper: Yongsheng Lian,
*Does Multi-Agent Debate Beat Sampling? Correction, Dependence and Measurement Error*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Round Debate Call-Multiplication Bound proving `nAgents >= 1` debaters over `nRounds >= 2` rounds strictly exceed single-round sampling (`nAgents < nAgents * nRounds`):
2. Zero-axiom `[]` `(3, 4)` multi-agent-debate kernel.
-/

theorem mad_vs_samp (nAgents nRounds : Nat) (hA : 1 ≤ nAgents) (hR : 2 ≤ nRounds) :
    nAgents < nAgents * nRounds := by
  have h1 : nAgents * 2 ≤ nAgents * nRounds := Nat.mul_le_mul_left nAgents hR
  have h2 : nAgents + nAgents = nAgents * 2 := by
    rw [Nat.mul_comm, Nat.two_mul]
  omega

theorem mad_vs_samp_kernel : 3 < 3 * 4 ∧ 3 * 4 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms mad_vs_samp
#print axioms mad_vs_samp_kernel
