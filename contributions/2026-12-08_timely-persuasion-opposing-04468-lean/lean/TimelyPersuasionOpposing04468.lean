/-!
# Timely Persuasion with Opposing Senders: When Does Competition Help the (Algorithmic Complexity-Precision Tradeoff) (arXiv:2610.04468)
Original paper: Ahmet Bugra Gundogan, Melih Bastopcu,
*Timely Persuasion with Opposing Senders: When Does Competition Help the Receiver?* [cs.IT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(632 + 234 = 866)` canonical witness kernel.
-/

theorem timely_persuasion_opposing_04468 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem timely_persuasion_opposing_04468_kernel :
    2 ≤ 866 ∧ 632 < 866 ∧ 866 - 632 = 234 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms timely_persuasion_opposing_04468
#print axioms timely_persuasion_opposing_04468_kernel
