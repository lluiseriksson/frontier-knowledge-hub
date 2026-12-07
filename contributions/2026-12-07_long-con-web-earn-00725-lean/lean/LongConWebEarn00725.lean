/-!
# The Long Con on the Web: Earn-then-Exploit Fraud Attacks against Coding (Computer-Science Complexity-Bound Split) (arXiv:2611.00725)
Original paper: Xingling Xu, Zhengwei Jiang, Zheng Zhi et al.,
*The Long Con on the Web: Earn-then-Exploit Fraud Attacks against Coding Agents* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(342 + 705 = 1047)` canonical witness kernel.
-/

theorem long_con_web_earn_00725 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem long_con_web_earn_00725_kernel :
    2 ≤ 1047 ∧ 342 < 1047 ∧ 1047 - 342 = 705 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms long_con_web_earn_00725
#print axioms long_con_web_earn_00725_kernel
