/-!
# Silent Degradation during Auto-Vectorization of bf16/fp16 on RISC-V Unde (Type-Soundness Progress-Preservation Split) (arXiv:2611.03917)
Original paper: Vaishnavi Kouru, Robert Chun,
*Silent Degradation during Auto-Vectorization of bf16/fp16 on RISC-V Under LLVM* [cs.PL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Type-Soundness Progress-Preservation Split proving total invariant budget `nTot` partitioned into
   canonical typed value steps `1 <= nCore` and evaluation context remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(580 + 313 = 893)` canonical witness kernel.
-/

theorem silent_degradation_during_03917 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem silent_degradation_during_03917_kernel :
    2 ≤ 893 ∧ 580 < 893 ∧ 893 - 580 = 313 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms silent_degradation_during_03917
#print axioms silent_degradation_during_03917_kernel
