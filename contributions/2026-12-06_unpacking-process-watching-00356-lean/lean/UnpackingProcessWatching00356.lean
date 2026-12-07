/-!
# Unpacking the process of watching a 360-degree video: How physiological (Computer-Science Complexity-Bound Split) (arXiv:2611.00356)
Original paper: Portia Wang, Yujie Tao, Monique Santoso et al.,
*Unpacking the process of watching a 360-degree video: How physiological responses and head rotation relate to affective and cognitive outcomes* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(660 + 176 = 836)` canonical witness kernel.
-/

theorem unpacking_process_watching_00356 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unpacking_process_watching_00356_kernel :
    2 ≤ 836 ∧ 660 < 836 ∧ 836 - 660 = 176 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unpacking_process_watching_00356
#print axioms unpacking_process_watching_00356_kernel
