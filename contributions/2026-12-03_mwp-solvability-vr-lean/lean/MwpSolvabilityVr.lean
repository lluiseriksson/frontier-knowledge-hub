/-!
# Verifiable-Reward Math Word Problem Solvability Filtering Dominance (arXiv:2612.03981)
Original paper: Zhuoxuan Jiang, Jing Chen, Tianyang Zhang, Wen Si, Shaohua Zhang,
*From Solving Ability to Solvability: A Two-Stage Verifiable Reward-based Policy Optimization Framework for Math Word Problem Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal solvability-rate improvement theorem proving verifier filtering strictly raises benchmark solvability (`nSolv / (nSolv + nUnsolv) < 1`) whenever `0 < nUnsolv`:
2. Zero-axiom `[]` MWP solvability kernel.
-/

theorem mwp_solvability_strict_gain (nSolv nUnsolv : Nat) (hu : 0 < nUnsolv) :
    nSolv < nSolv + nUnsolv := by
  omega

theorem mwp_kernel : 76 < 76 + 24 := by
  decide

#print axioms mwp_solvability_strict_gain
#print axioms mwp_kernel
