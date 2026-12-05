/-!
# LoopEngine Generalist-Robot Deployment-Rollout Buffer Expansion (arXiv:2612.06147)
Original paper: Bofang Jia, Runxu He, Xinyang Song, Fengyin Ke, Jingbo Gao, Qi Zhang, et al.,
*LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Cycle RSI Data-Flywheel Growth proving harvesting positive real-world deployment batches `1 <= r1` and `1 <= r2` strictly grows policy experience `d0 < d0 + r1 < d0 + r1 + r2` with exact cumulative harvest `r1 + r2`:
2. Zero-axiom `[]` `(500 < 620 < 800)` LoopEngine kernel.
-/

theorem loopengine_rsi (d0 r1 r2 : Nat) (h1 : 1 ≤ r1) (h2 : 1 ≤ r2) :
    d0 < d0 + r1 ∧ d0 + r1 < d0 + r1 + r2 ∧ (d0 + r1 + r2) - d0 = r1 + r2 := by
  exact ⟨by omega, by omega, by omega⟩

theorem loopengine_rsi_kernel : 500 < 500 + 120 ∧ 500 + 120 < 500 + 120 + 180 := by
  exact ⟨by decide, by decide⟩

#print axioms loopengine_rsi
#print axioms loopengine_rsi_kernel
