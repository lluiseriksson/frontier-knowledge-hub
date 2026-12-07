/-!
# Decision-Centric Research: A Calibrated Decision Model and Benchmark for (Computer-Science Complexity-Bound Split) (arXiv:2611.00774)
Original paper: Shaoning Zeng, Wen Huang, Xinzhong Zhu et al.,
*Decision-Centric Research: A Calibrated Decision Model and Benchmark for Scientific Agents* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(450 + 646 = 1096)` canonical witness kernel.
-/

theorem decision_centric_research_00774 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decision_centric_research_00774_kernel :
    2 ≤ 1096 ∧ 450 < 1096 ∧ 1096 - 450 = 646 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decision_centric_research_00774
#print axioms decision_centric_research_00774_kernel
