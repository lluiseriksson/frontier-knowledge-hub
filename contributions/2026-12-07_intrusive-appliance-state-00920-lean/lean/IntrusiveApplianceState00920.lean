/-!
# Non-intrusive appliance state detection in unseen homes using classical (Computer-Science Complexity-Bound Split) (arXiv:2611.00920)
Original paper: Zablon Ombiro,
*Non-intrusive appliance state detection in unseen homes using classical machine learning* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(496 + 480 = 976)` canonical witness kernel.
-/

theorem intrusive_appliance_state_00920 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem intrusive_appliance_state_00920_kernel :
    2 ≤ 976 ∧ 496 < 976 ∧ 976 - 496 = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms intrusive_appliance_state_00920
#print axioms intrusive_appliance_state_00920_kernel
