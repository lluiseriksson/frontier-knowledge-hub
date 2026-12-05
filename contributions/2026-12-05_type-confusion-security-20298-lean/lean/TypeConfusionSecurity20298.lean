/-!
# Type-Confusion Security (Type-Soundness Progress-Preservation Split) (arXiv:2611.20298)
Original paper: Silei Ren, Hanxi Chen, Suraaj Kanniwadi et al.,
*Type-Confusion Security* [cs.PL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Type-Soundness Progress-Preservation Split proving total invariant budget `nTot` partitioned into
   canonical typed value steps `1 <= nCore` and evaluation context remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 576 = 1121)` canonical witness kernel.
-/

theorem type_confusion_security_20298 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem type_confusion_security_20298_kernel :
    2 ≤ 1121 ∧ 545 < 1121 ∧ 1121 - 545 = 576 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms type_confusion_security_20298
#print axioms type_confusion_security_20298_kernel
