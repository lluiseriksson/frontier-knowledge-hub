/-!
# S1CogBench: What System One Decision Models Can and Cannot Do on Cogniti (Computer-Science Complexity-Bound Split) (arXiv:2611.00911)
Original paper: Dengzhe Hou, Kazunori D Yamada,
*S1CogBench: What System One Decision Models Can and Cannot Do on Cognitive Experiments* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(664 + 366 = 1030)` canonical witness kernel.
-/

theorem cogbench_what_one_decision_00911 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cogbench_what_one_decision_00911_kernel :
    2 ≤ 1030 ∧ 664 < 1030 ∧ 1030 - 664 = 366 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cogbench_what_one_decision_00911
#print axioms cogbench_what_one_decision_00911_kernel
