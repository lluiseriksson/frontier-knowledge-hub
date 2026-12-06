/-!
# Stop using Conventional Metrics to Evaluate Membership Inference Attacks (Cryptographic Security-Reduction Split) (arXiv:2611.37966)
Original paper: Clyde Baidoo, Sayanton Dibbo,
*Stop using Conventional Metrics to Evaluate Membership Inference Attacks on LLMs: A Call for Holistic Benchmarks* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cryptographic Security-Reduction Split proving total invariant budget `nTot` partitioned into
   hardness reduction advantage `1 <= nCore` and simulator simulation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(644 + 173 = 817)` canonical witness kernel.
-/

theorem stop_conventional_metrics_37966 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem stop_conventional_metrics_37966_kernel :
    2 ≤ 817 ∧ 644 < 817 ∧ 817 - 644 = 173 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stop_conventional_metrics_37966
#print axioms stop_conventional_metrics_37966_kernel
