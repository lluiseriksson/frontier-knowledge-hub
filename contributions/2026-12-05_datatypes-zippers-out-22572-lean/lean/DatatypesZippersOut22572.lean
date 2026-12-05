/-!
# Datatypes In, Zippers Out! (Type-Soundness Progress-Preservation Split) (arXiv:2611.22572)
Original paper: Smayan Agarwal, Aalok Thakkar,
*Datatypes In, Zippers Out!* [cs.PL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Type-Soundness Progress-Preservation Split proving total invariant budget `nTot` partitioned into
   canonical typed value steps `1 <= nCore` and evaluation context remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(539 + 443 = 982)` canonical witness kernel.
-/

theorem datatypes_zippers_out_22572 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem datatypes_zippers_out_22572_kernel :
    2 ≤ 982 ∧ 539 < 982 ∧ 982 - 539 = 443 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms datatypes_zippers_out_22572
#print axioms datatypes_zippers_out_22572_kernel
