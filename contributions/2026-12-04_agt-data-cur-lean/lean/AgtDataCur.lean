/-!
# Agentic Data Curation Trajectory-Filtering Purity Lift Bound (arXiv:2612.06252)
Original paper: Xinyue Zhu, Shuangyu Xie, Kaiyuan Chen, Uksang Yoo, Yuke Zhu, Linxi Fan, Spencer Huang, Ken Goldberg,
*Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Data-Curation Purity Gain proving pruning `1 <= kDrop <= nBad` noisy demonstrations while retaining `1 <= nGood` expert rollouts strictly improves purity in exact cross-multiplied form `nGood * (nGood + (nBad - kDrop)) < nGood * (nGood + nBad)`:
2. Zero-axiom `[]` `(60/100 < 60/70 -> 60 * 70 < 60 * 100)` data-curation kernel.
-/

theorem agt_data_cur (nGood nBad kDrop : Nat)
    (hG : 1 ≤ nGood) (hPos : 1 ≤ kDrop) (hLe : kDrop ≤ nBad) :
    nGood * (nGood + (nBad - kDrop)) < nGood * (nGood + nBad) := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

theorem agt_data_cur_kernel : 60 * (60 + (40 - 30)) < 60 * (60 + 40) := by
  decide

#print axioms agt_data_cur
#print axioms agt_data_cur_kernel
