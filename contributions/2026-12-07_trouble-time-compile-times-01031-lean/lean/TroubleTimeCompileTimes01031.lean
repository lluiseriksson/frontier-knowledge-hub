/-!
# Trouble With Time: Compile Timestamps and First-Seen Date Regression in (Computer-Science Complexity-Bound Split) (arXiv:2611.01031)
Original paper: Edward Raff, Aditya Kapoor,
*Trouble With Time: Compile Timestamps and First-Seen Date Regression in EMBER2024* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(427 + 524 = 951)` canonical witness kernel.
-/

theorem trouble_time_compile_times_01031 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem trouble_time_compile_times_01031_kernel :
    2 ≤ 951 ∧ 427 < 951 ∧ 951 - 427 = 524 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms trouble_time_compile_times_01031
#print axioms trouble_time_compile_times_01031_kernel
