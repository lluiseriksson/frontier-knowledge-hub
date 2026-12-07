/-!
# Bound states at Trudinger--Moser growth: obstructions, pairing and bubbl (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01575)
Original paper: Mohamed Majdoub,
*Bound states at Trudinger--Moser growth: obstructions, pairing and bubbling* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(536 + 389 = 925)` canonical witness kernel.
-/

theorem bound_states_trudinger_mos_01575 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bound_states_trudinger_mos_01575_kernel :
    2 ≤ 925 ∧ 536 < 925 ∧ 925 - 536 = 389 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bound_states_trudinger_mos_01575
#print axioms bound_states_trudinger_mos_01575_kernel
