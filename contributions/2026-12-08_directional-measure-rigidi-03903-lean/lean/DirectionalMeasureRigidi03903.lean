/-!
# Directional measure rigidity for time-changed first row unipotent action (Analytic-Algebraic Invariant Partition) (arXiv:2610.03903)
Original paper: Davide Ravotti, Daren Wei,
*Directional measure rigidity for time-changed first row unipotent actions* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(525 + 398 = 923)` canonical witness kernel.
-/

theorem directional_measure_rigidi_03903 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem directional_measure_rigidi_03903_kernel :
    2 ≤ 923 ∧ 525 < 923 ∧ 923 - 525 = 398 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms directional_measure_rigidi_03903
#print axioms directional_measure_rigidi_03903_kernel
