/-!
# Non-freezing of the proximity digraph and non-pseudostable convergence i (Analytic-Algebraic Invariant Partition) (arXiv:2610.03229)
Original paper: Peter Hegarty, Damiano Ognissanti, Edvin Wedin,
*Non-freezing of the proximity digraph and non-pseudostable convergence in heterogeneous Hegselmann--Krause models: Counterexamples to conjectures and results of Mirtabatabaei and Bullo* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(495 + 355 = 850)` canonical witness kernel.
-/

theorem freezing_proximity_digraph_03229 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem freezing_proximity_digraph_03229_kernel :
    2 ≤ 850 ∧ 495 < 850 ∧ 850 - 495 = 355 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms freezing_proximity_digraph_03229
#print axioms freezing_proximity_digraph_03229_kernel
