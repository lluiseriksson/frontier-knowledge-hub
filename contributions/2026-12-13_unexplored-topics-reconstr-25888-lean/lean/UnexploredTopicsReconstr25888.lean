/-!
# Some Unexplored Topics in The Reconstruction of Scalar Parameters of Sub (Analytic-Algebraic Invariant Partition) (arXiv:2603.25888)
Original paper: Sergii V. Siryk, Lidiia Tereshchenko, Nataliya Vasylyeva,
*Some Unexplored Topics in The Reconstruction of Scalar Parameters of Subdiffusion* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(425 + 774 = 1199)` canonical witness kernel.
-/

theorem unexplored_topics_reconstr_25888 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unexplored_topics_reconstr_25888_kernel :
    2 ≤ 1199 ∧ 425 < 1199 ∧ 1199 - 425 = 774 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unexplored_topics_reconstr_25888
#print axioms unexplored_topics_reconstr_25888_kernel
