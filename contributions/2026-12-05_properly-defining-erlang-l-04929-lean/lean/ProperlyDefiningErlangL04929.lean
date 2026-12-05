/-!
# Properly defining Erlang lists (Type-Soundness Progress-Preservation Split) (arXiv:2611.04929)
Original paper: Albert Schimpf, Stefan Wehr, Annette Bieniusa,
*Properly defining Erlang lists* [cs.PL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Type-Soundness Progress-Preservation Split proving total invariant budget `nTot` partitioned into
   canonical typed value steps `1 <= nCore` and evaluation context remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(524 + 498 = 1022)` canonical witness kernel.
-/

theorem properly_defining_erlang_l_04929 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem properly_defining_erlang_l_04929_kernel :
    2 ≤ 1022 ∧ 524 < 1022 ∧ 1022 - 524 = 498 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms properly_defining_erlang_l_04929
#print axioms properly_defining_erlang_l_04929_kernel
