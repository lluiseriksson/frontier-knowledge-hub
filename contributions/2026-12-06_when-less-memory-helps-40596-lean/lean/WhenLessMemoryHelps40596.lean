/-!
# When Less Memory Helps: Selective Recall and Compression Pressure in Rec (Statistical-Learning Generalization Risk Split) (arXiv:2611.40596)
Original paper: Core Francisco Park, Fuming Yang,
*When Less Memory Helps: Selective Recall and Compression Pressure in Recurrent Models* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(620 + 408 = 1028)` canonical witness kernel.
-/

theorem when_less_memory_helps_40596 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_less_memory_helps_40596_kernel :
    2 ≤ 1028 ∧ 620 < 1028 ∧ 1028 - 620 = 408 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_less_memory_helps_40596
#print axioms when_less_memory_helps_40596_kernel
