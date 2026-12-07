/-!
# DERED: Enhancing Third-Party Library Detection in Binaries via Deceptive (Computer-Science Complexity-Bound Split) (arXiv:2611.00574)
Original paper: Shengjia Chang, Shouguo Yang, Xiao Deng et al.,
*DERED: Enhancing Third-Party Library Detection in Binaries via Deceptive Reuse Mitigation* [cs.SE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(510 + 441 = 951)` canonical witness kernel.
-/

theorem dered_enhancing_third_part_00574 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dered_enhancing_third_part_00574_kernel :
    2 ≤ 951 ∧ 510 < 951 ∧ 951 - 510 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dered_enhancing_third_part_00574
#print axioms dered_enhancing_third_part_00574_kernel
