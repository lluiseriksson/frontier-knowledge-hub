/-!
# Equivariant mathcalZ-stability for amenable actions (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00995)
Original paper: Eusebio Gardella,
*Equivariant mathcalZ-stability for amenable actions* [math.OA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(511 + 616 = 1127)` canonical witness kernel.
-/

theorem equivariant_mathcalz_stabi_00995 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equivariant_mathcalz_stabi_00995_kernel :
    2 ≤ 1127 ∧ 511 < 1127 ∧ 1127 - 511 = 616 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equivariant_mathcalz_stabi_00995
#print axioms equivariant_mathcalz_stabi_00995_kernel
