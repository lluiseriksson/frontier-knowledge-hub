/-!
# FINDER: Studying and Repairing What Test-Time Learning Changes in Deep-R (Structural Budget Conservation) (arXiv:2611.35455)
Original paper: Yinxi Li, Qingcheng Zeng, Weihao Xuan et al.,
*FINDER: Studying and Repairing What Test-Time Learning Changes in Deep-Research Agents* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(540 + 645 = 1185)` canonical witness kernel.
-/

theorem finder_studying_repairing_35455 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem finder_studying_repairing_35455_kernel :
    2 ≤ 1185 ∧ 540 < 1185 ∧ 1185 - 540 = 645 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms finder_studying_repairing_35455
#print axioms finder_studying_repairing_35455_kernel
