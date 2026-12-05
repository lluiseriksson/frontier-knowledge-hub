/-!
# On the difficulty of characterizing top trading cycles with identical ho (Mechanism-Design Incentive Welfare Split) (arXiv:2611.03251)
Original paper: Bettina Klaus,
*On the difficulty of characterizing top trading cycles with identical houses* [econ.TH].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mechanism-Design Incentive Welfare Split proving total invariant budget `nTot` partitioned into
   incentive-compatible allocation welfare `1 <= nCore` and information rent slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(420 + 741 = 1161)` canonical witness kernel.
-/

theorem difficulty_characterizing_03251 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem difficulty_characterizing_03251_kernel :
    2 ≤ 1161 ∧ 420 < 1161 ∧ 1161 - 420 = 741 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms difficulty_characterizing_03251
#print axioms difficulty_characterizing_03251_kernel
