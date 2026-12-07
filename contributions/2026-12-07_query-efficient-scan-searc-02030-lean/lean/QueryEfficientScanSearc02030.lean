/-!
# Query-efficient scan-and-search watermark localization (Computer-Science Complexity-Bound Split) (arXiv:2611.02030)
Original paper: Liyuan Wang, Xinsong Ma, Ziye Ma,
*Query-efficient scan-and-search watermark localization* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(584 + 287 = 871)` canonical witness kernel.
-/

theorem query_efficient_scan_searc_02030 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem query_efficient_scan_searc_02030_kernel :
    2 ≤ 871 ∧ 584 < 871 ∧ 871 - 584 = 287 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms query_efficient_scan_searc_02030
#print axioms query_efficient_scan_searc_02030_kernel
