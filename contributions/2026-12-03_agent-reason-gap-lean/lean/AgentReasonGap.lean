/-!
# Coding-Agent Trajectory Reasoning Gap: Missing-Supervision Majority Theorem (arXiv:2612.02919)
Original paper: Qin Wang, Afsoun Owji, Hang Yin, and Guangyi Liu,
*Actions Without Reasons: Filling the Reasoning Gap in a Large-Scale Public Dataset of Real Coding-Agent Trajectories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal trajectory-supervision partition theorem (`n_reas + n_miss = N`):
   proves missing-reasoning turns strictly outnumber reasoned turns (`n_reas < n_miss`) IFF
   reasoned turns are strictly below half the corpus (`2 * n_reas < N`)!
2. Zero-axiom `[]` `(176 reasoned + 824 missing = 1000 -> 824 > 820 = 82% missing)` kernel.
-/

theorem agent_reasoning_gap_majority_universal (nreas nmiss N : Nat)
    (hsum : nreas + nmiss = N) :
    nreas < nmiss ↔ 2 * nreas < N :=
  ⟨fun h => by omega, fun h => by omega⟩

theorem agent_reason_gap_kernel :
    (176 + 824 = 1000) ∧ (820 < 824) ∧ (2 * 176 < 1000) :=
  ⟨rfl, by decide, by decide⟩

#print axioms agent_reasoning_gap_majority_universal
#print axioms agent_reason_gap_kernel
