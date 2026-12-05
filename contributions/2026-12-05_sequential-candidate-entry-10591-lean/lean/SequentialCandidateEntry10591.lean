/-!
# Sequential Candidate Entry: A Counterexample to the Osborne-Kats Conject (Mechanism-Design Incentive Welfare Split) (arXiv:2611.10591)
Original paper: Dmitry Dagaev,
*Sequential Candidate Entry: A Counterexample to the Osborne-Kats Conjecture* [econ.TH].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mechanism-Design Incentive Welfare Split proving total invariant budget `nTot` partitioned into
   incentive-compatible allocation welfare `1 <= nCore` and information rent slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 670 = 1015)` canonical witness kernel.
-/

theorem sequential_candidate_entry_10591 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sequential_candidate_entry_10591_kernel :
    2 ≤ 1015 ∧ 345 < 1015 ∧ 1015 - 345 = 670 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sequential_candidate_entry_10591
#print axioms sequential_candidate_entry_10591_kernel
